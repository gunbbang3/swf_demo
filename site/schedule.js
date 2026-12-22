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
  for (const [id, s] of Object.entries(doc).filter(([k]) => !k.startsWith("_"))) {
    if (!known.has(id)) {
      err(`${id}가 project.json의 lineups에 없습니다`);
      continue;
    }
    const ids = new Set();
    const stages = (s.stages || []).filter(e => {
      if (!e.id || !e.name || !isDate(e.start)) return err(`${id}의 단계 ${e.name ?? e.id}에 id, name, 올바른 start가 필요합니다`), false;
      if (ids.has(e.id)) return err(`${id}에 단계 id ${e.id}가 두 번 나옵니다`), false;
      return ids.add(e.id);
    });
    const sw = (s.sw_releases || []).filter(r => {
      const name = r.task ?? r.name;
      if (r.stage && !ids.has(r.stage)) return err(`${id}의 ${name}가 가리키는 단계 ${r.stage}가 없습니다`), false;
      if (r.task) return tasks.has(r.task) || (err(`${id}의 배포 task ${r.task}를 찾을 수 없습니다`), false);
      if (!r.name || !isDate(r.start) || !isDate(r.end) || r.start > r.end) return err(`${id}의 SW 배포 ${name}에 name과 올바른 start, end가 필요합니다`), false;
      return true;
    });
    schedule[id] = { stages, sw_releases: sw };
  }
  return { ...result, model: { ...result.model, schedule }, errors: [...result.errors, ...errors] };
}
