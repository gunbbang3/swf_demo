// schedule/schedule.json(제품 개발 단계와 SW 배포 계획)을 검사해 이슈 데이터에 붙인다.
// 브라우저, 배포 전 검사, 서버가 함께 쓴다. 형식은 schedule/README.md에 있다.
import { isDate } from "./tickets.js";

export const SCHEDULE_PATH = "schedule/schedule.json";

/** result: buildModel 또는 Jira 조회 결과. text: schedule.json 본문, 없으면 undefined */
export function withSchedule(result, text) {
  if (text === undefined) return result;
  const errors = [], schedule = {}, { lineups, releases, closed } = result.model;
  const err = m => errors.push(`${SCHEDULE_PATH}: ${m}`);
  let doc = {};
  try {
    doc = JSON.parse(text);
  } catch (e) {
    err(e.message);
  }
  const tasks = new Set([...releases, ...closed].map(r => r.key)), known = new Set(lineups.map(l => l.id));
  const stages = (doc.stages || []).filter(s => (s.id && s.name) || (err("stages의 항목에는 id와 name이 필요합니다"), false));
  const order = stages.map(s => s.id);
  for (const [id, s] of Object.entries(doc).filter(([k]) => k !== "stages" && !k.startsWith("_"))) {
    if (!known.has(id)) {
      err(`${id}가 project.json의 lineups에 없습니다`);
      continue;
    }
    const products = new Map();
    for (const p of s.products || []) {
      if (!p.id || !p.name) err(`${id}의 제품 ${p.name ?? p.id}에 id와 name이 필요합니다`);
      else if (products.has(p.id)) err(`${id}에 제품 id ${p.id}가 두 번 나옵니다`);
      else {
        for (const [k, d] of Object.entries(p.stages || {})) {
          if (!order.includes(k)) err(`${p.name}의 단계 ${k}가 stages에 없습니다`);
          else if (!isDate(d)) err(`${p.name}의 ${k} 시작일이 잘못됐습니다: ${d}`);
        }
        const list = stages.filter(x => isDate(p.stages?.[x.id])).map(x => ({ ...x, start: p.stages[x.id] }));
        const bad = list.find((x, i) => i && x.start <= list[i - 1].start);
        if (bad) err(`${p.name}의 ${bad.name} 시작일이 앞 단계보다 늦어야 합니다`);
        else products.set(p.id, { id: p.id, name: p.name, stages: list });
      }
    }
    const sw = (s.sw_releases || []).filter(r => {
      if (r.task) return tasks.has(r.task) || (err(`${id}의 배포 task ${r.task}를 찾을 수 없습니다`), false);
      return (r.name && isDate(r.start) && isDate(r.end) && r.start <= r.end) || (err(`${id}의 SW 배포 ${r.name}에 name과 올바른 start, end가 필요합니다`), false);
    }).map(r => ({ ...r, targets: (r.targets || []).filter(t =>
      products.get(t.product)?.stages.some(x => x.id === t.stage) || (err(`${id}의 ${r.task ?? r.name}가 가리키는 ${t.product}/${t.stage}가 없습니다`), false)) }));
    schedule[id] = { products: [...products.values()], sw_releases: sw };
  }
  return { ...result, model: { ...result.model, schedule }, errors: [...result.errors, ...errors] };
}
