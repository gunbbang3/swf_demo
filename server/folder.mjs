import { existsSync, readdirSync, readFileSync } from "node:fs";
import { join } from "node:path";
import { SCHEDULE_PATH } from "../site/schedule.js";
import { isTicketPath } from "../site/tickets.js";

export const readSchedule = root => existsSync(join(root, SCHEDULE_PATH)) ? readFileSync(join(root, SCHEDULE_PATH), "utf8") : undefined;

/** 저장소의 issue/ 폴더와 일정을 { 경로: 본문 }으로 읽는다. */
export function readTickets(root) {
  const paths = readdirSync(join(root, "issue"), { recursive: true }).map(p => "issue/" + p.replaceAll("\\", "/"));
  const schedule = readSchedule(root);
  const files = Object.fromEntries(paths.filter(p => isTicketPath(p) || p === "issue/project.json").sort()
    .map(p => [p, readFileSync(join(root, p), "utf8")]));
  return schedule === undefined ? files : { ...files, [SCHEDULE_PATH]: schedule };
}
