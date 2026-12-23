// traceability/ 폴더의 Markdown으로 요구사항 → 코드 → 단위테스트 연결을 따라가 누락을 찾는다.
// 형식은 traceability/README.md에 있다. 브라우저와 배포 전 검사가 함께 쓴다.
// 잘못된 파일은 빼고 계산하며 이유를 errors에 담는다.
import { frontMatter, tables } from "./markdown.js";
import { isDate } from "./tickets.js";

const DIR = "traceability/modules/";
export const isTracePath = p => p.startsWith(DIR) && p.endsWith(".md");

export const KINDS = { impl: "구현 누락", test: "단위검증 누락", code: "요구사항 없는 코드", tc: "요구사항 없는 테스트", broken: "끊어진 링크", suspect: "재확인 필요" };
const ASILS = ["QM", "TCL", "A", "B", "C", "D"], STATES = ["승인", "검토 중", "폐기"], ACTIONS = ["조치 중", "예외 승인"];

/** 요구사항의 내용과 ASIL로 만든 버전(FNV-1a). 링크에 적힌 버전과 다르면 요구사항이 바뀐 것이다. */
export function version(text, asil) {
  let h = 0x811c9dc5;
  for (const b of new TextEncoder().encode(`${text.replace(/\s+/g, " ").trim()}\n${asil}`)) h = Math.imul(h ^ b, 0x01000193);
  return (h >>> 0).toString(16).padStart(8, "0");
}

const oneOf = (list, v, name) => {
  if (!list.includes(v)) throw new Error(`${name}은(는) ${list.join(", ")} 중 하나여야 합니다: ${v || "없음"}`);
  return v;
};
const links = s => (s || "").split(",").map(x => x.trim()).filter(Boolean).map(x => {
  const [id, ver = ""] = x.split("@");
  return { id: id.trim(), ver: ver.trim() };
});

function parse(text) {
  const T = tables(text);
  if (!T["요구사항"]) throw new Error("요구사항 표가 없습니다");
  const seen = new Set();
  const reqs = T["요구사항"].map(r => {
    const id = r.ID, body = r["내용"];
    if (!id || !body) throw new Error(`요구사항의 ID나 내용이 없습니다: ${id || body || "빈 줄"}`);
    if (seen.has(id)) throw new Error(`요구사항 ID가 겹칩니다: ${id}`);
    seen.add(id);
    const asil = oneOf(ASILS, r.ASIL, `${id}의 ASIL`);
    return { id, text: body, asil, st: oneOf(STATES, r["상태"], `${id}의 상태`), ver: version(body, asil) };
  });
  const code = (T["코드"] || []).map(r => {
    if (!r["위치"]) throw new Error("코드 표에 위치가 없는 줄이 있습니다");
    return { target: r["위치"], links: links(r["요구사항"]) };
  });
  const tests = (T["단위테스트"] || []).map(r => {
    if (!r["타깃"] || !r["테스트"]) throw new Error("단위테스트 표에 타깃이나 테스트가 없는 줄이 있습니다");
    return { target: `${r["타깃"]} ${r["테스트"]}`, suite: r["타깃"], name: r["테스트"], links: links(r["요구사항"]) };
  });
  const acts = new Map((T["조치"] || []).map(r => {
    const at = `조치 표의 ${r["대상"]}`, state = oneOf(ACTIONS, r["처리"], `${at} 처리`);
    if (r["기한"] && r["기한"] !== "-" && !isDate(r["기한"])) throw new Error(`${at} 기한이 잘못됐습니다: ${r["기한"]}`);
    if (state === "예외 승인" && !r["메모"]) throw new Error(`${at}: 예외 승인에는 메모에 사유를 적어야 합니다`);
    const v = k => (r[k] && r[k] !== "-" ? r[k] : null);
    return [`${oneOf(Object.values(KINDS), r["누락"], `${at} 누락`)} ${r["대상"]}`, { state, owner: v("담당"), due: v("기한"), ticket: v("티켓"), note: v("메모") }];
  }));
  const history = (T["이력"] || []).map(r => {
    const n = ["요구사항", "추적 완료", "누락"].map(k => (/^\d+$/.test(r[k]) ? Number(r[k]) : NaN));
    if (!isDate(r["날짜"]) || n.some(isNaN)) throw new Error(`이력의 날짜나 숫자가 잘못됐습니다: ${r["날짜"]}`);
    return { date: r["날짜"], reqs: n[0], traced: n[1], gaps: n[2] };
  });
  return { module: frontMatter(text).module, reqs, code, tests, acts, history };
}

/** files: { "traceability/modules/adas/dms.md": 본문 }, quality: buildQuality가 만든 값 (실패한 테스트를 가져온다) */
export function buildTrace(files, { modules, quality, asOf }) {
  const errors = [], known = new Set(modules.map(m => m.p)), parsed = new Map(), reqs = new Map();
  for (const path of Object.keys(files).filter(isTracePath).sort()) {
    const p = "//" + path.slice(DIR.length, -3);
    try {
      if (!known.has(p)) throw new Error("SW 카탈로그에 없는 모듈입니다");
      const m = parse(files[path]), dup = m.reqs.find(r => reqs.has(r.id));
      if (m.module !== p) throw new Error(`module(${m.module})이 파일 경로와 다릅니다`);
      if (dup) throw new Error(`요구사항 ${dup.id}가 ${reqs.get(dup.id).p}에도 있습니다`);
      for (const r of m.reqs) reqs.set(r.id, { ...r, p, code: [], tests: [], items: [] });
      parsed.set(p, { ...m, items: [] });
    } catch (e) {
      errors.push(`${path}: ${e.message}`);
    }
  }

  const failures = new Map((quality?.modules || []).map(m => [m.p, m.failures || []]));
  const failed = (p, t) => (failures.get(p) || []).some(f => f.suite === t.suite && (f.name === t.name || f.name.startsWith(t.name + " / ")));
  const add = (p, kind, target, text, asil, req) => {
    const act = parsed.get(p).acts.get(`${KINDS[kind]} ${target}`) ?? null;
    const item = { kind, target, text, asil, act, exempt: act?.state === "예외 승인", late: act?.state === "조치 중" && !!act.due && act.due < asOf };
    parsed.get(p).items.push(item);
    req?.items.push(item);
  };
  const asilOf = new Map(modules.map(m => [m.p, m.asil]));

  for (const [p, m] of parsed) for (const [list, side, kind] of [[m.code, "code", "code"], [m.tests, "tests", "tc"]]) for (const x of list) {
    const bad = [];
    for (const l of x.links) {
      const r = reqs.get(l.id);
      if (!r) bad.push(`${l.id}: 없는 요구사항`);
      else if (r.st === "폐기") bad.push(`${l.id}: 폐기된 요구사항`);
      if (r) r[side].push({ target: x.target, name: x.name, suite: x.suite, stale: l.ver !== r.ver, fail: side === "tests" && failed(p, x) });
    }
    if (!x.links.length) add(p, kind, x.target, "", asilOf.get(p));
    if (bad.length) add(p, "broken", x.target, bad.join(", "), asilOf.get(p));
  }
  for (const r of reqs.values()) {
    if (r.st !== "승인") continue;
    if (!r.code.length) add(r.p, "impl", r.id, r.text, r.asil, r);
    if (!r.tests.length) add(r.p, "test", r.id, r.text, r.asil, r);
    const c = r.code.filter(x => x.stale).length, t = r.tests.filter(x => x.stale).length;
    if (c + t) add(r.p, "suspect", r.id, r.text, r.asil, r);
  }

  const list = modules.map(({ p }) => {
    const m = parsed.get(p), path = `${DIR}${p.slice(2)}.md`;
    if (!m) return { p, path, none: true, broken: path in files };
    const rs = m.reqs.map(({ id }) => {
      const { items, p: _, ...r } = reqs.get(id), open = new Set(items.filter(i => !i.exempt).map(i => i.kind));
      return { ...r, hasCode: !open.has("impl"), hasTest: !open.has("test"), traced: !open.size, passed: !open.has("test") && !r.tests.some(t => t.fail),
        kinds: [...open], exempt: items.filter(i => i.exempt).map(i => i.kind) };
    });
    const ok = rs.filter(r => r.st === "승인"), count = k => ok.filter(r => r[k]).length, open = m.items.filter(i => !i.exempt).length;
    const sum = { reqs: ok.length, code: count("hasCode"), tests: count("hasTest"), passed: ok.filter(r => r.passed).length, traced: count("traced"), gaps: open };
    const history = [...m.history.filter(h => h.date < asOf).sort((a, b) => (a.date < b.date ? -1 : 1)), { date: asOf, reqs: sum.reqs, traced: sum.traced, gaps: sum.gaps }];
    return { p, path, ...sum, list: rs, items: m.items, history };
  });
  return { errors, trace: { modules: list, count: parsed.size } };
}

/** 모듈의 이력을 날짜별로 더한다. 그날 값이 없는 모듈은 직전 값을 쓴다. */
export function traceTrend(mods) {
  const dates = [...new Set(mods.flatMap(m => (m.history || []).map(h => h.date)))].sort();
  return dates.map(date => {
    const t = { date, reqs: 0, traced: 0, gaps: 0 };
    for (const m of mods) {
      const h = (m.history || []).filter(x => x.date <= date).at(-1);
      if (h) for (const k of ["reqs", "traced", "gaps"]) t[k] += h[k];
    }
    return t;
  });
}
