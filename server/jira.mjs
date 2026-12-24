// Jira Cloud에서 배포 task 계층을 읽어 site/tickets.js의 buildModel과 같은 모양으로 돌려준다.
// 이슈 유형, 링크 이름, 라벨 규칙은 config/jira.json에 있다.
import { THROUGHPUT_DAYS, daysBetween, lastRun, today } from "../site/tickets.js";

const FIELDS = ["summary", "issuetype", "status", "labels", "duedate", "created", "updated",
  "statuscategorychangedate", "resolutiondate", "issuelinks", "parent", "description", "components"];

// Atlassian Document Format -> 줄 단위 텍스트
const adfText = n => !n ? "" : typeof n === "string" ? n : n.type === "text" ? n.text ?? ""
  : (n.content || []).map(adfText).join("") + (["paragraph", "heading", "listItem", "codeBlock"].includes(n.type) ? "\n" : "");
const keyValues = text => Object.fromEntries(text.split("\n").map(l => l.match(/^\s*([a-z_]+)\s*:\s*(.+?)\s*$/)).filter(Boolean).map(m => [m[1], m[2]]));
const sum = (a, k) => a.reduce((s, x) => s + x[k], 0);

export function jiraSource({ base, email, token, config: C, lineups = [] }) {
  base = base.replace(/\/+$/, "");
  const headers = { Authorization: "Basic " + Buffer.from(`${email}:${token}`).toString("base64"), Accept: "application/json", "Content-Type": "application/json" };
  const P = C.label_prefix, pf = C.points_field, fields = pf ? [...FIELDS, pf] : FIELDS;
  const label = (f, prefix) => f.labels.find(l => l.startsWith(prefix))?.slice(prefix.length);
  const known = new Set(lineups.map(l => l.id)), lineupsOf = f => f.labels.filter(l => l.startsWith(P.lineup)).map(l => l.slice(P.lineup.length)).filter(id => known.has(id));
  const state = f => ({ done: "done", indeterminate: "doing" })[f.status.statusCategory.key] ?? "todo";
  // Jira 시각에는 시간대가 붙어 있으므로 날짜로 자르기 전에 현지 시각으로 바꾼다
  const localDate = s => /T/.test(s) ? new Date(Date.parse(s.replace(/([+-]\d\d)(\d\d)$/, "$1:$2")) + C.timezone_offset_hours * 36e5).toISOString().slice(0, 10) : s;

  async function search(name) {
    const jql = C.jql[name].replaceAll("{project}", C.project), out = [];
    for (let next; ;) {
      const r = await fetch(base + "/rest/api/3/search/jql", { method: "POST", headers, signal: AbortSignal.timeout(20e3),
        body: JSON.stringify({ jql, fields, maxResults: 100, ...(next && { nextPageToken: next }) }) });
      if (!r.ok) throw new Error(`Jira ${name} 조회 ${r.status}: ${(await r.text()).slice(0, 300)}`);
      const page = await r.json();
      out.push(...page.issues || []);
      next = page.nextPageToken;
      if (!next || page.isLast) return out;
    }
  }
  const contained = i => (i.fields.issuelinks || []).filter(l => l.outwardIssue && (C.contains_link.includes(l.type.outward) || C.contains_link.includes(l.type.name))).map(l => l.outwardIssue.key);
  const points = f => typeof f[pf] === "number" ? f[pf] : Number(label(f, P.points) ?? 1);

  return async () => {
    const [rel, crs, smokes, dev, itv] = await Promise.all(["release", "cr_epic", "smoke_epic", "dev_task", "itv_task"].map(search));
    const asOf = today(C.timezone_offset_hours), days = s => daysBetween(localDate(s), asOf);
    const crKeys = new Set(crs.map(e => e.key)), smokeKeys = new Set(smokes.map(e => e.key));
    const warnings = [], tasks = {}, runs = {}, relOf = {}, modcr = {};
    for (const { key, fields: f } of dev) if (f.parent) {
      const pt = points(f), st = state(f);
      (tasks[f.parent.key] ??= []).push({ key, title: f.summary, pt, st, done: st === "done" ? pt : 0, resolved: f.resolutiondate });
    }
    for (const { key, fields: f } of itv) if (f.parent) {
      const d = keyValues(adfText(f.description)), res = (d.result ?? label(f, "result:") ?? "").toLowerCase();
      if (!/^(pass|fail)/.test(res)) { warnings.push(`${key}: 통합검증 결과(result)가 없습니다`); continue; }
      (runs[f.parent.key] ??= []).push({ key, date: d.date ?? localDate(f.created), res: res.slice(0, 4), passed: Number(d.passed ?? 0), total: Number(d.total ?? 0),
        crs: Number(d.crs ?? 0), cl: d.cl ?? "", dur: Number(d.duration_h ?? 0), cause: d.cause ?? "" });
    }
    const relFields = Object.fromEntries(rel.map(r => [r.key, r.fields]));
    const isDone = r => state(r.fields) === "done", start = f => localDate(f.created);
    const closed = rel.filter(isDone).map(r => {
      const f = r.fields, resolved = f.resolutiondate ? localDate(f.resolutiondate) : null;
      return { key: r.key, name: f.summary, start: start(f), end: resolved ?? f.duedate ?? asOf, lu: lineupsOf(f),
        due: f.duedate ?? null, resolved, last: lastRun(runs[contained(r).find(k => smokeKeys.has(k))]) };
    });
    for (const r of rel.filter(isDone)) for (const k of contained(r)) if (crKeys.has(k)) relOf[k] = r.key;
    const releases = rel.filter(r => !isDone(r)).map(r => {
      const f = r.fields, keys = contained(r), smoke = keys.filter(k => smokeKeys.has(k)), vel = label(f, P.velocity);
      for (const k of keys) if (crKeys.has(k)) relOf[k] = r.key;
      if (smoke.length !== 1) warnings.push(`${r.key}의 smoketest epic이 ${smoke.length}개입니다 (1개여야 함)`);
      if (!f.duedate) warnings.push(`${r.key}: 목표일(duedate)이 없어 오늘로 계산합니다`);
      const recent = keys.flatMap(k => tasks[k] || []).filter(t => t.resolved && days(t.resolved) <= THROUGHPUT_DAYS);
      if (lineups.length && !lineupsOf(f).length) warnings.push(`${r.key}에 제품 라인업이 없어 모든 라인업에 표시합니다`);
      return { key: r.key, lu: lineupsOf(f), name: f.summary, domain: label(f, P.domain) ?? "", start: start(f), target: f.duedate ?? asOf,
        vel: vel ? Number(vel) : Math.max(sum(recent, "done") / 4, 1), smoke: smoke.length ? { key: smoke[0], runs: runs[smoke[0]] || [] } : null };
    });
    const epics = crs.map(({ key, fields: f }) => {
      const byLabel = C.stages.indexOf(label(f, P.stage)), done = state(f) === "done";
      const st = byLabel >= 0 ? byLabel : C.stage_by_status[f.status.name] ?? (done ? 5 : 0);
      const ts = (tasks[key] || []).map(({ resolved, ...t }) => t), team = label(f, P.team) ?? f.components?.[0]?.name ?? "", mod = label(f, P.module);
      if (mod) modcr[key] = "//" + mod;
      return { key, title: f.summary, team, rel: relOf[key] ?? null, lu: lineupsOf(relFields[relOf[key]] ?? f), st,
        recent: st === 5 && !!f.resolutiondate && days(f.resolutiondate) <= THROUGHPUT_DAYS, done: sum(ts, "done"), total: sum(ts, "pt"),
        age: st < 5 ? days(label(f, P.stage_since) ?? f.statuscategorychangedate ?? f.created) : 0, idle: days(f.updated),
        ci: label(f, P.ci) ?? "none", asil: (label(f, P.asil) ?? "QM").toUpperCase(), blk: f.labels.includes("blocked") ? "차단됨" : null, tasks: ts };
    });
    const all = [...rel, ...crs, ...smokes, ...dev, ...itv];
    return { errors: [], warnings, model: { source: "jira", count: all.length, asOf, lineups, releases, closed, epics, modcr,
      urls: Object.fromEntries(all.map(i => [i.key, `${base}/browse/${i.key}`])) } };
  };
}
