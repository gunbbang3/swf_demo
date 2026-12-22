// quality/ 폴더의 Markdown을 SW 품질 화면의 데이터로 바꾼다. 형식은 quality/README.md에 있다.
// 브라우저와 배포 전 검사가 함께 쓴다. 잘못된 파일은 빼고 계산하며 이유를 errors에 담는다.
import { isDate } from "./tickets.js";

export const GATES_PATH = "quality/gates.md";
const DIR = "quality/modules/", DAYS = 28;
export const isQualityPath = p => p === GATES_PATH || (p.startsWith(DIR) && p.endsWith(".md"));

const COUNTS = ["mandatory", "required", "advisory", "new", "deviations", "deviations_pending", "tests", "failed", "skipped", "time_s"];
const COVER = { statement: ["lines", "lines_hit"], branch: ["branches", "branches_hit"], mcdc: ["mcdc", "mcdc_hit"] };
const COLS = [...COUNTS, ...Object.values(COVER).flat()];
const HEAD = { Mandatory: "mandatory", Required: "required", Advisory: "advisory", "신규": "new", "deviation 승인": "deviations", "deviation 검토 중": "deviations_pending",
  "테스트": "tests", "실패": "failed", "건너뜀": "skipped", "시간(초)": "time_s", "구문": "statement", "분기": "branch", "MC/DC": "mcdc" };
const LEVELS = { Mandatory: "mandatory", Required: "required", Advisory: "advisory" };
const STATES = ["기존", "신규", "deviation 승인", "deviation 검토 중"];
const GATE_KEYS = ["mandatory", "required", "new", "failed", "skipped", "statement", "branch", "mcdc"];
const LABEL = { mandatory: "Mandatory 위반", required: "Required 위반", new: "신규 위반", failed: "테스트 실패", skipped: "건너뛴 테스트",
  statement: "구문 커버리지", branch: "분기 커버리지", mcdc: "MC/DC 커버리지" };

const addDays = (d, n) => new Date(Date.parse(d) + n * 864e5).toISOString().slice(0, 10);
const cells = line => line.trim().replace(/^\||\|$/g, "").split(/(?<!\\)\|/).map(c => c.trim().replaceAll("\\|", "|"));

/** 제목마다 첫 번째 표를 { 제목: [{ 열 이름: 값 }] }으로 읽는다. */
function tables(text) {
  const out = {};
  let title = "", head = null;
  for (const line of text.split(/\r?\n/)) {
    const h = line.match(/^#+\s+(.+?)\s*$/);
    if (h) [title, head] = [h[1], null];
    else if (!line.trim().startsWith("|")) head = null;
    else if (!head) {
      if (!out[title]) out[title] = [], head = cells(line);
    } else if (!/^[\s|:-]+$/.test(line)) {
      const c = cells(line);
      out[title].push(Object.fromEntries(head.map((k, i) => [k, c[i] ?? ""])));
    }
  }
  return out;
}

function number(row, key) {
  const v = Number(row[key]);
  if (!row[key] || !(v >= 0)) throw new Error(`${key} 값이 잘못됐습니다: ${row[key] ?? "없음"}`);
  return v;
}

function coverage(row) {
  const out = {};
  for (const [name, key] of [["구문", "statement"], ["분기", "branch"], ["MC/DC", "mcdc"]]) {
    const [found, hit] = COVER[key], v = row[name] ?? "-", m = v.match(/^(\d+)\s*\/\s*(\d+)$/);
    if (!m && v !== "-" && v !== "") throw new Error(`${name} 커버리지는 "실행된 수/전체 수"로 적어야 합니다: ${v}`);
    out[hit] = m ? Number(m[1]) : 0;
    out[found] = m ? Number(m[2]) : 0;
    if (out[hit] > out[found]) throw new Error(`${name} 커버리지의 실행된 수가 전체보다 큽니다: ${v}`);
  }
  return out;
}

function parseModule(text) {
  const front = Object.fromEntries((text.match(/^---\r?\n([\s\S]*?)\r?\n---/)?.[1] ?? "").split(/\r?\n/).map(l => l.match(/^(\w+):\s*(.*?)\s*$/)).filter(Boolean).map(m => [m[1], m[2]]));
  if (!isDate(front.measured)) throw new Error(`measured 날짜가 잘못됐습니다: ${front.measured ?? "없음"}`);
  const T = tables(text), row = Object.fromEntries(COLS.map(k => [k, 0]));
  const findings = [];
  for (const r of T["정적분석"] || []) {
    const level = LEVELS[r["등급"]], state = r["상태"] || "기존";
    if (!level) throw new Error(`등급은 ${Object.keys(LEVELS).join(", ")} 중 하나여야 합니다: ${r["등급"]}`);
    if (!STATES.includes(state)) throw new Error(`상태는 ${STATES.join(", ")} 중 하나여야 합니다: ${state}`);
    if (state === "deviation 승인") {
      row.deviations++;
      continue;
    }
    const at = r["위치"].match(/^(.*?)(?::(\d+))?$/), pending = state === "deviation 검토 중";
    // 권고(Advisory) 수준의 신규 위반은 게이트 대상이 아니다
    const fresh = state === "신규" && level !== "advisory";
    row[level]++;
    row.new += fresh;
    row.deviations_pending += pending;
    findings.push({ rule: r["규칙"], level, text: r["내용"], file: at[1], line: at[2] ?? "", new: fresh, pending });
  }
  const ut = T["단위테스트"]?.[0], files = (T["커버리지"] || []).map(r => ({ file: r["파일"], ...coverage(r) }));
  if (!ut) throw new Error("단위테스트 표가 없습니다");
  if (!files.length) throw new Error("커버리지 표가 없습니다");
  const failures = (T["실패한 테스트"] || []).map(r => ({ name: r["테스트"], suite: r["타깃"], text: r["내용"] }));
  Object.assign(row, { tests: number(ut, "전체"), skipped: number(ut, "건너뜀"), time_s: number(ut, "시간(초)"), failed: failures.length });
  if (row.failed + row.skipped > row.tests) throw new Error("실패와 건너뛴 테스트가 전체보다 많습니다");
  for (const k of Object.values(COVER).flat()) row[k] = files.reduce((s, f) => s + f[k], 0);
  const history = (T["이력"] || []).map(r => {
    if (!isDate(r["날짜"])) throw new Error(`이력의 날짜가 잘못됐습니다: ${r["날짜"]}`);
    return [r["날짜"], { ...Object.fromEntries(Object.entries(HEAD).filter(([, k]) => COUNTS.includes(k)).map(([name, k]) => [k, number(r, name)])), ...coverage(r) }];
  });
  return { module: front.module, measured: front.measured, row, findings, failures, files, history: new Map([...history, [front.measured, row]]) };
}

function parseGates(text) {
  const rows = Object.values(tables(text)).flat().filter(r => r["등급"]);
  if (!rows.length) throw new Error("기준 표가 없습니다");
  return Object.fromEntries(rows.map(r => [r["등급"], Object.fromEntries(Object.entries(HEAD).filter(([, k]) => GATE_KEYS.includes(k)).map(([name, k]) => [k, r[name] === "-" ? null : number(r, name)]))]));
}

/** 게이트를 통과하지 못한 항목. 비어 있으면 통과다. */
function check(row, gate) {
  const fails = [];
  for (const k of GATE_KEYS) {
    if (gate[k] == null) continue;
    if (!COVER[k]) {
      if (row[k] > gate[k]) fails.push({ k, label: LABEL[k], value: row[k], limit: gate[k] });
      continue;
    }
    const [found, hit] = COVER[k], v = row[found] ? row[hit] / row[found] * 100 : null;
    // 88.96%가 89.0%로 반올림돼 기준을 넘은 것처럼 보이지 않도록 버림한다
    if (v === null || v < gate[k]) fails.push({ k, label: LABEL[k], value: v === null ? null : Math.floor(v * 10) / 10, limit: gate[k] });
  }
  return fails;
}

/** 날짜별 합계. 그날 결과가 없는 모듈은 직전 값을 이어 써서 누락이 개선처럼 보이지 않게 한다. */
function trendOf(mods, first) {
  const trend = [], current = new Map();
  for (const m of mods) {
    const before = [...m.history.keys()].filter(d => d < first).sort().at(-1);
    if (before) current.set(m.module, m.history.get(before));
  }
  for (let i = 0; i < DAYS; i++) {
    const date = addDays(first, i), ran = mods.filter(m => m.history.has(date));
    for (const m of ran) current.set(m.module, m.history.get(date));
    if (!current.size) continue;
    const t = { date, ran: ran.length, gate_pass: ran.filter(m => !check(m.history.get(date), m.gate).length).length };
    for (const k of COLS) t[k] = [...current.values()].reduce((s, r) => s + r[k], 0);
    trend.push(t);
  }
  return trend;
}

/** files: { "quality/modules/adas/dms.md": 본문 }, modules: SW 카탈로그의 모듈, lineups·asOf: 이슈 데이터의 값 */
export function buildQuality(files, { modules, lineups = [], asOf }) {
  const errors = [], known = new Map(modules.map(m => [m.p, m])), parsed = new Map();
  let gates = {};
  try {
    gates = parseGates(files[GATES_PATH] ?? "");
    for (const asil of new Set(modules.map(m => m.asil))) if (!gates[asil]) errors.push(`${GATES_PATH}: ${asil} 등급의 기준이 없습니다`);
  } catch (e) {
    errors.push(`${GATES_PATH}: ${e.message}`);
  }
  for (const [path, text] of Object.entries(files)) {
    if (!path.startsWith(DIR)) continue;
    const p = "//" + path.slice(DIR.length, -3);
    try {
      if (!known.has(p)) throw new Error("SW 카탈로그에 없는 모듈입니다");
      const m = parseModule(text), gate = gates[known.get(p).asil];
      if (m.module !== p) throw new Error(`module(${m.module})이 파일 경로와 다릅니다`);
      if (gate) parsed.set(p, { ...m, gate, lu: known.get(p).lu || [] });
    } catch (e) {
      errors.push(`${path}: ${e.message}`);
    }
  }
  const last_night = addDays(asOf, -1), first = addDays(last_night, 1 - DAYS), all = [...parsed.values()];
  const list = modules.map(({ p }) => {
    const m = parsed.get(p), path = `${DIR}${p.slice(2)}.md`;
    if (!m) return { p, path, measured: null, status: "none", fails: [], broken: path in files };
    const stale = Math.max(0, Math.round((Date.parse(last_night) - Date.parse(m.measured)) / 864e5)), fails = check(m.row, m.gate);
    let fail_days = 0;
    while (m.history.get(addDays(m.measured, -fail_days))?.failed) fail_days++;
    return { p, path, ...m.row, measured: m.measured, stale, fail_days, fails, findings: m.findings, failures: m.failures, files: m.files,
      status: stale ? "stale" : fails.length ? "fail" : "pass" };
  });
  return { errors, quality: { last_night, gates, modules: list, count: all.length, trend: trendOf(all, first),
    trends: Object.fromEntries(lineups.map(l => [l.id, trendOf(all.filter(m => !m.lu.length || m.lu.includes(l.id)), first)])) } };
}
