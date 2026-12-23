#!/usr/bin/env node
// issue/의 티켓, schedule/의 일정, quality/의 품질, traceability/의 추적성 데이터를 검사하고, 화면이 처음 그릴 때 쓸 원문 묶음(site/data/tickets.json)을 만든다.
// 계산은 하지 않는다. 화면은 이 묶음으로 바로 그린 뒤 저장소에서 최신 내용을 읽는다.
// 오류가 있으면 실패로 끝난다.
import { createHash } from "node:crypto";
import { execFileSync } from "node:child_process";
import { readFileSync, writeFileSync } from "node:fs";
import { buildQuality } from "../site/quality.js";
import { SCHEDULE_PATH, withSchedule } from "../site/schedule.js";
import { buildModel } from "../site/tickets.js";
import { buildTrace } from "../site/trace.js";
import { readQuality, readSchedule, readTickets, readTrace } from "../server/folder.mjs";

const files = { ...readTickets("."), ...readSchedule("."), ...readQuality("."), ...readTrace(".") };
const { model, errors, warnings } = withSchedule(buildModel(files), files[SCHEDULE_PATH]);
const { modules } = JSON.parse(readFileSync("site/data/catalog.json", "utf8"));   // collect_owners.py가 먼저 만든다
const q = buildQuality(files, { modules, lineups: model.lineups, asOf: model.asOf });
const t = buildTrace(files, { modules, quality: q.quality, asOf: model.asOf });
errors.push(...q.errors, ...t.errors);
for (const w of warnings) console.error("규칙 위반: " + w);
if (errors.length) {
  console.error("티켓, 일정, 품질, 추적성 데이터에 오류가 있습니다:\n  " + errors.join("\n  "));
  process.exit(1);
}
const blobSha = t => createHash("sha1").update(`blob ${Buffer.byteLength(t)}\0`).update(t).digest("hex");
const commit = execFileSync("git", ["rev-parse", "HEAD"], { encoding: "utf8" }).trim();
const out = { commit, files: Object.fromEntries(Object.entries(files).map(([p, text]) => [p, { sha: blobSha(text), text }])) };
writeFileSync("site/data/tickets.json", JSON.stringify(out));
console.error(`issue: 티켓 ${model.count}개, 배포 task ${model.releases.length}개, CR epic ${model.epics.length}개, 품질 모듈 ${q.quality.count}개, 추적성 모듈 ${t.trace.count}개 -> site/data/tickets.json`);
