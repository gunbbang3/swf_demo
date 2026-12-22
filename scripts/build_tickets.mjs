#!/usr/bin/env node
// issue/ 폴더의 티켓과 schedule/의 일정을 검사하고, 화면이 처음 그릴 때 쓸 원문 묶음(site/data/tickets.json)을 만든다.
// 계산은 하지 않는다. 화면은 이 묶음으로 바로 그린 뒤 저장소에서 최신 티켓을 읽는다.
// 티켓에 오류가 있으면 실패로 끝난다.
import { createHash } from "node:crypto";
import { execFileSync } from "node:child_process";
import { writeFileSync } from "node:fs";
import { SCHEDULE_PATH, withSchedule } from "../site/schedule.js";
import { buildModel } from "../site/tickets.js";
import { readTickets } from "../server/folder.mjs";

const files = readTickets("."), { model, errors, warnings } = withSchedule(buildModel(files), files[SCHEDULE_PATH]);
for (const w of warnings) console.error("규칙 위반: " + w);
if (errors.length) {
  console.error("티켓이나 일정에 오류가 있습니다:\n  " + errors.join("\n  "));
  process.exit(1);
}
const blobSha = t => createHash("sha1").update(`blob ${Buffer.byteLength(t)}\0`).update(t).digest("hex");
const commit = execFileSync("git", ["rev-parse", "HEAD"], { encoding: "utf8" }).trim();
const out = { commit, files: Object.fromEntries(Object.entries(files).map(([p, text]) => [p, { sha: blobSha(text), text }])) };
writeFileSync("site/data/tickets.json", JSON.stringify(out));
console.error(`issue: 티켓 ${model.count}개, 배포 task ${model.releases.length}개, CR epic ${model.epics.length}개 -> site/data/tickets.json`);
