// 요구사항 → 코드 → 단위테스트 연결을 따라가 누락을 찾는다.
// 입력은 sphinx-needs 빌드에서 뽑은 trace.json(scripts/collect_trace.py) 또는 StrictDoc 빌드에서 뽑은
// sdoc.json(scripts/collect_sdoc.py)이다. 형식은 같고, StrictDoc에는 요구사항의 지문(fp)이 없다.

export const KINDS = { impl: "구현 누락", test: "단위검증 누락", code: "요구사항 없는 코드", tc: "요구사항 없는 테스트", broken: "끊어진 링크", suspect: "재확인 필요" };
export const STATES = { draft: "검토 중", approved: "승인", obsolete: "폐기" };
const GAPS = { missing_impl: ["impl"], missing_test: ["test"], suspect: ["suspect"], broken_link: ["broken"], no_requirement: ["code", "tc"] };

/** data: trace.json 또는 sdoc.json, quality: buildQuality가 만든 값 (실패한 테스트를 가져온다) */
export function buildTrace(data, { modules, quality, asOf }) {
  const reqs = new Map(), acts = new Map(), items = {};
  for (const [p, m] of Object.entries(data.modules)) {
    items[p] = [];
    for (const r of m.reqs) reqs.set(r.id, { ...r, p, code: [], tests: [], items: [] });
    for (const a of m.acts) for (const kind of GAPS[a.gap]) acts.set(`${kind} ${a.to}`, a);
  }
  const failures = new Map((quality?.modules || []).map(m => [m.p, m.failures || []]));
  const failed = (p, t) => (failures.get(p) || []).some(f => f.suite === t.suite && (f.name === t.title || f.name.startsWith(t.title + " / ")));
  const add = (p, kind, item, req) => {
    const act = acts.get(`${kind} ${item.id}`) ?? null;
    const x = { kind, ...item, act, exempt: act?.st === "waived", late: act?.st === "open" && !!act.due && act.due < asOf };
    items[p]?.push(x);
    req?.items.push(x);
  };
  const asilOf = new Map(modules.map(m => [m.p, m.asil]));

  for (const [p, m] of Object.entries(data.modules)) {
    const asil = asilOf.get(p);
    for (const [side, kind] of [["code", "code"], ["tests", "tc"]]) for (const x of m[side]) {
      const bad = [];
      for (const l of x.links) {
        const r = reqs.get(l.id);
        if (!r || r.st === "obsolete") bad.push(`${l.id}: ${r ? "폐기된" : "없는"} 요구사항`);
        // 표식에 지문이 없거나 지금 요구사항과 다르면 다시 확인해야 한다
        r?.[side].push({ id: x.id, title: x.title, at: x.at, url: x.url, doc: x.doc, stale: !!r.fp && (!l.ver || !r.fp.startsWith(l.ver)), fail: side === "tests" && failed(p, x) });
      }
      const item = { id: x.id, at: x.at, url: x.url, doc: x.doc, asil };
      if (!x.links.length) add(p, kind, { ...item, text: x.title });
      if (bad.length) add(p, "broken", { ...item, text: bad.join(", ") });
    }
    for (const u of m.untagged) add(p, u.side === "code" ? "code" : "tc", { id: null, at: u.at, asil, text: "표식이 없는 함수" });
  }
  for (const r of reqs.values()) {
    if (r.st !== "approved") continue;
    const item = { id: r.id, title: r.title, text: r.text, doc: r.doc, asil: r.asil };
    if (!r.code.length) add(r.p, "impl", item, r);
    if (!r.tests.length) add(r.p, "test", item, r);
    if ([...r.code, ...r.tests].some(x => x.stale)) add(r.p, "suspect", item, r);
  }

  const list = modules.map(({ p }) => {
    const m = data.modules[p], path = `monorepo/${p.slice(2)}/docs/${data.file || "requirements.rst"}`;
    if (!m) return { p, path, none: true };
    const rs = m.reqs.map(({ id }) => {
      const { items: its, p: _, ...r } = reqs.get(id), open = new Set(its.filter(i => !i.exempt).map(i => i.kind));
      return { ...r, hasCode: !open.has("impl"), hasTest: !open.has("test"), traced: !open.size, passed: !open.has("test") && !r.tests.some(t => t.fail),
        kinds: [...open], exempt: its.filter(i => i.exempt).map(i => i.kind) };
    });
    const ok = rs.filter(r => r.st === "approved"), count = k => ok.filter(r => r[k]).length;
    const sum = { reqs: ok.length, code: count("hasCode"), tests: count("hasTest"), passed: ok.filter(r => r.passed).length, traced: count("traced"), gaps: items[p].filter(i => !i.exempt).length };
    const history = [...m.history.filter(h => h.date < asOf).sort((a, b) => (a.date < b.date ? -1 : 1)), { date: asOf, reqs: sum.reqs, traced: sum.traced, gaps: sum.gaps }];
    return { p, path, ...sum, list: rs, items: items[p], history };
  });
  return { modules: list, generated: data.generated, commit: data.commit, docs: data.docs || "docs/" };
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

/** 두 도구의 결과에서 서로 다른 요구사항과 연결을 찾는다. a, b는 buildTrace의 modules */
export function compareTrace(a, b) {
  const FIELDS = { title: "제목", text: "내용", asil: "ASIL", st: "상태" }, out = [];
  const index = mods => new Map(mods.flatMap(m => (m.list || []).map(r => [r.id, { ...r, p: m.p }])));
  const A = index(a), B = index(b), at = (r, side) => r[side].map(x => x.at).sort().join("\n");
  for (const id of [...new Set([...A.keys(), ...B.keys()])].sort()) {
    const x = A.get(id), y = B.get(id);
    if (!x || !y) { out.push({ id, p: (x || y).p, only: x ? "a" : "b", what: [] }); continue; }
    const what = Object.entries(FIELDS).filter(([k]) => x[k] !== y[k]).map(([, v]) => v);
    if (at(x, "code") !== at(y, "code")) what.push("연결된 코드");
    if (at(x, "tests") !== at(y, "tests")) what.push("연결된 단위테스트");
    if (what.length) out.push({ id, p: x.p, what });
  }
  return out;
}
