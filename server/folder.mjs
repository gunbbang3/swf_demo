import { existsSync, readdirSync, readFileSync } from "node:fs";
import { join } from "node:path";
import { isQualityPath } from "../site/quality.js";
import { SCHEDULE_PATH } from "../site/schedule.js";
import { isTicketPath } from "../site/tickets.js";
import { isTracePath } from "../site/trace.js";

/** 저장소의 dir 폴더에서 조건에 맞는 파일을 { 경로: 본문 }으로 읽는다. */
function read(root, dir, wanted) {
  if (!existsSync(join(root, dir))) return {};
  const paths = readdirSync(join(root, dir), { recursive: true }).map(p => dir + "/" + p.replaceAll("\\", "/"));
  return Object.fromEntries(paths.filter(wanted).sort().map(p => [p, readFileSync(join(root, p), "utf8")]));
}

export const readTickets = root => read(root, "issue", p => isTicketPath(p) || p === "issue/project.json");
export const readSchedule = root => read(root, "schedule", p => p === SCHEDULE_PATH);
export const readQuality = root => read(root, "quality", isQualityPath);
export const readTrace = root => read(root, "traceability", isTracePath);
