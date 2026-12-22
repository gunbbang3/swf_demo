import { readdirSync, readFileSync } from "node:fs";
import { join } from "node:path";
import { isTicketPath } from "../site/tickets.js";

/** 저장소의 issue/ 폴더를 { 경로: 본문 }으로 읽는다. */
export function readTickets(root) {
  const paths = readdirSync(join(root, "issue"), { recursive: true }).map(p => "issue/" + p.replaceAll("\\", "/"));
  return Object.fromEntries(paths.filter(p => isTicketPath(p) || p === "issue/project.json").sort()
    .map(p => [p, readFileSync(join(root, p), "utf8")]));
}
