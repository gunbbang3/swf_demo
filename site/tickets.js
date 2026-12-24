// issue/ 폴더의 Markdown 티켓을 대시보드 데이터로 바꾼다.
// 브라우저(site/live.js), 배포 전 검사(scripts/build_tickets.mjs), 서버(server/server.mjs)가 함께 쓴다.
//
//   배포 task --contains--> CR epic        <--parent-- SW 개발 task
//             --contains--> Smoketest epic <--parent-- 통합검증 task
//
// 잘못된 티켓은 빼고 나머지로 계산하며, 이유를 errors에 담는다.

export const STAGES = ["Backlog", "분석", "개발", "리뷰", "검증", "완료"];
export const THROUGHPUT_DAYS = 28;
const RELEASE = "배포 task", CR = "CR epic", SMOKE = "Smoketest epic", DEV = "SW 개발 task", ITV = "통합검증 task";
const TASK_STATE = { "할 일": "todo", "진행 중": "doing", "완료": "done" };
const REQUIRED = {
  [RELEASE]: ["summary", "status", "due"],
  [CR]: ["summary", "status", "status_since", "updated", "team"],
  [SMOKE]: ["summary", "status"],
  [DEV]: ["summary", "status", "parent", "points"],
  [ITV]: ["summary", "status", "parent", "date", "result", "passed", "total"],
};
const LISTS = new Set(["contains", "included", "lineup"]);
const DATES = new Set(["due", "status_since", "updated", "created", "resolved", "date", "start"]);
const NUMBERS = new Set(["points", "velocity", "passed", "total", "duration_h"]);

export const isDate = s => /^\d{4}-\d\d-\d\d$/.test(s) && !isNaN(Date.parse(s)) && new Date(s).toISOString().startsWith(s);
export const today = offsetHours => new Date(Date.now() + offsetHours * 36e5).toISOString().slice(0, 10);
/** 마지막 통합검증 결과. 결과가 없으면 null */
export const lastRun = runs => (runs || []).reduce((a, r) => (!a || r.date > a.date ? r : a), null);
export const daysBetween = (from, to) => Math.max(Math.round((Date.parse(to) - Date.parse(from)) / 864e5), 0);
export const isTicketPath = p => /^issue\/.+\.md$/.test(p) && !p.endsWith("/README.md");

function parse(path, text, errors) {
  const lines = text.split(/\r?\n/), end = lines.findIndex((l, i) => i && l.trim() === "---");
  if (lines[0].trim() !== "---" || end < 0) {
    errors.push(`${path}: --- 로 감싼 필드가 없습니다`);
    return null;
  }
  const f = {};
  for (const line of lines.slice(1, end)) {
    if (!line.trim() || line.trimStart().startsWith("#")) continue;
    const at = line.indexOf(":"), k = line.slice(0, at).trim(), v = line.slice(at + 1).trim();
    if (at < 0) errors.push(`${path}: 읽을 수 없는 줄: ${line}`);
    else if (LISTS.has(k)) f[k] = v.replace(/^\[|\]$/g, "").split(",").map(x => x.trim()).filter(Boolean);
    else if (v) {
      if ((DATES.has(k) && !isDate(v)) || (NUMBERS.has(k) && !Number.isFinite(Number(v)))) errors.push(`${path}: ${k} 값이 잘못됐습니다: ${v}`);
      else f[k] = NUMBERS.has(k) ? Number(v) : v;
    }
  }
  return f;
}

function load(files, errors) {
  const issues = new Map();
  for (const path of Object.keys(files).filter(isTicketPath).sort()) {
    const before = errors.length, f = parse(path, files[path], errors);
    if (!f) continue;
    const name = path.split("/").pop().slice(0, -3), need = REQUIRED[f.type];
    if (f.key !== name) errors.push(`${path}: key(${f.key})가 파일 이름과 다릅니다`);
    if (issues.has(f.key)) errors.push(`${path}: ${f.key}가 ${issues.get(f.key).path}에도 있습니다`);
    if (!need) errors.push(`${path}: 알 수 없는 type: ${f.type}`);
    else {
      for (const k of need) if (!(k in f)) errors.push(`${path}: 필수 필드 ${k}가 없습니다`);
      const allowed = f.type === CR ? STAGES : Object.keys(TASK_STATE);
      if (f.status && !allowed.includes(f.status)) errors.push(`${path}: status는 ${allowed.join(", ")} 중 하나여야 합니다: ${f.status}`);
      if (f.type === ITV && f.result && !["pass", "fail"].includes(f.result)) errors.push(`${path}: result는 pass 또는 fail이어야 합니다`);
    }
    if (errors.length === before) issues.set(f.key, { ...f, path });
  }
  return issues;
}

/** files: { "issue/cr/CR-1.md": "본문", "issue/project.json": "..." } */
export function buildModel(files, { urlBase = "" } = {}) {
  const errors = [], warnings = [], issues = load(files, errors), type = k => issues.get(k)?.type, owner = {};
  let conf = {};
  try {
    conf = JSON.parse(files["issue/project.json"] ?? "{}");
    if (conf.as_of && !isDate(conf.as_of)) throw new Error(`as_of 값이 잘못됐습니다: ${conf.as_of}`);
  } catch (e) {
    errors.push(`issue/project.json: ${e.message}`);
    conf = {};
  }
  const asOf = conf.as_of || today(conf.timezone_offset_hours ?? 9), days = s => daysBetween(s, asOf);

  for (const [key, f] of issues) {
    const want = { [DEV]: CR, [ITV]: SMOKE }[f.type];
    if (want && type(f.parent) !== want) {
      errors.push(`${f.path}: parent ${f.parent}가 ${want}이 아닙니다`);
      issues.delete(key);
      continue;
    }
    f.contains = (f.contains || []).filter(c => {
      if (type(c) !== CR && type(c) !== SMOKE) errors.push(`${f.path}: contains의 ${c}가 CR epic이나 Smoketest epic이 아닙니다`);
      else if (owner[c]) errors.push(`${f.path}: ${c}가 ${owner[c]}에도 연결돼 있습니다`);
      else return (owner[c] = key);
      return false;
    });
    f.included = (f.included || []).filter(c => type(c) === CR || (errors.push(`${f.path}: included의 ${c}가 CR epic이 아닙니다`), false));
  }

  // 제품 라인업. CR epic은 자신을 묶은 배포 task의 라인업을 따르고, 미연결 CR만 자기 lineup 필드를 쓴다
  const lineups = conf.lineups || [], known = new Set(lineups.map(l => l.id));
  const lineupsOf = f => (f.lineup || []).filter(id => known.has(id));
  if (lineups.length) for (const f of issues.values()) {
    for (const id of f.lineup || []) if (!known.has(id)) errors.push(`${f.path}: lineup의 ${id}가 project.json에 없습니다`);
    if ((f.type === RELEASE || (f.type === CR && !owner[f.key])) && !lineupsOf(f).length) warnings.push(`${f.key}에 제품 라인업이 없어 모든 라인업에 표시합니다`);
  }

  const of = t => [...issues.values()].filter(f => f.type === t);
  const tasks = {}, runs = {};
  for (const t of of(DEV)) {
    const st = TASK_STATE[t.status];
    (tasks[t.parent] ??= []).push({ key: t.key, title: t.summary, pt: t.points, st, done: st === "done" ? t.points : 0 });
  }
  for (const t of of(ITV)) {
    (runs[t.parent] ??= []).push({ key: t.key, date: t.date, res: t.result, passed: t.passed, total: t.total,
      crs: t.included.length, cl: t.cl ?? "", dur: t.duration_h ?? 0, cause: t.cause ?? "" });
  }
  const releases = of(RELEASE).filter(r => r.status !== "완료").map(r => {
    const smoke = r.contains.filter(c => type(c) === SMOKE);
    if (smoke.length !== 1) warnings.push(`${r.key}의 smoketest epic이 ${smoke.length}개입니다 (1개여야 함)`);
    return { key: r.key, name: r.summary, domain: r.domain ?? "", start: r.start ?? r.created ?? null, target: r.due, vel: r.velocity ?? null, lu: lineupsOf(r),
      smoke: smoke.length ? { key: smoke[0], runs: runs[smoke[0]] || [] } : null };
  });
  // 완료된 배포. resolved가 없으면 간트 차트에는 due까지로 그리고, 배포 이력에는 완료일을 비워 둔다
  const closed = of(RELEASE).filter(r => r.status === "완료").map(r => {
    if (!r.resolved) warnings.push(`${r.key}: 완료일(resolved)이 없어 배포 이력에 완료일이 나오지 않습니다`);
    const smoke = r.contains.find(c => type(c) === SMOKE);
    return { key: r.key, name: r.summary, start: r.start ?? r.created ?? r.due, end: r.resolved ?? r.due, lu: lineupsOf(r),
      due: r.due, resolved: r.resolved ?? null, last: lastRun(runs[smoke]) };
  });
  const sum = (a, k) => a.reduce((s, x) => s + x[k], 0);
  const epics = of(CR).map(e => {
    const ts = tasks[e.key] || [], st = STAGES.indexOf(e.status);
    return { key: e.key, title: e.summary, team: e.team, rel: owner[e.key] ?? null, lu: lineupsOf(issues.get(owner[e.key]) ?? e), st,
      recent: st === 5 && !!e.resolved && days(e.resolved) <= THROUGHPUT_DAYS, done: sum(ts, "done"), total: sum(ts, "pt"),
      age: st < 5 ? days(e.status_since) : 0, idle: days(e.updated), ci: e.ci ?? "none", asil: e.asil ?? "QM", blk: e.blocked ?? null, tasks: ts };
  });
  const model = {
    source: "issue", count: issues.size, asOf, base: urlBase, lineups, releases, closed, epics,
    modcr: Object.fromEntries(of(CR).filter(e => e.module).map(e => [e.key, e.module])),
    urls: urlBase ? Object.fromEntries([...issues.values()].map(f => [f.key, urlBase + f.path])) : {},
  };
  return { model, errors, warnings };
}
