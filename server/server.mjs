#!/usr/bin/env node
// 대시보드와 /api/issues를 함께 제공하는 서버. 외부 패키지 없이 Node 20 이상에서 돈다.
//
//   JIRA_BASE_URL, JIRA_EMAIL, JIRA_API_TOKEN   셋 다 있으면 Jira를, 하나도 없으면 issue/ 폴더를 읽는다
//   CACHE_SECONDS   같은 결과를 다시 쓰는 시간 (기본 30). 보는 사람이 늘어도 Jira 조회 수는 늘지 않는다
//   HOST, PORT      기본 127.0.0.1:8080
//
// 이 서버에는 로그인 기능이 없다. 실제 Jira를 연결하면 사내망이나 SSO 프록시 뒤에 둔다.
import { createHash } from "node:crypto";
import { readFile } from "node:fs/promises";
import { readFileSync } from "node:fs";
import { createServer } from "node:http";
import { extname, join, normalize, sep } from "node:path";
import { fileURLToPath } from "node:url";
import { SCHEDULE_PATH, withSchedule } from "../site/schedule.js";
import { buildModel } from "../site/tickets.js";
import { readQuality, readSchedule, readTickets, readTrace } from "./folder.mjs";
import { jiraSource } from "./jira.mjs";

const ROOT = fileURLToPath(new URL("..", import.meta.url)), SITE = join(ROOT, "site");
const TYPES = { ".html": "text/html; charset=utf-8", ".js": "text/javascript; charset=utf-8", ".json": "application/json; charset=utf-8" };
const ttl = Number(process.env.CACHE_SECONDS || 30), host = process.env.HOST || "127.0.0.1", port = Number(process.env.PORT || 8080);

const { JIRA_BASE_URL: base, JIRA_EMAIL: email, JIRA_API_TOKEN: token } = process.env, set = [base, email, token].filter(Boolean).length;
if (set && set < 3) {
  console.error("JIRA_BASE_URL, JIRA_EMAIL, JIRA_API_TOKEN을 모두 설정하세요");
  process.exit(1);
}
const json = p => JSON.parse(readFileSync(join(ROOT, p), "utf8"));
const load = set ? jiraSource({ base, email, token, config: json("config/jira.json"), lineups: json("issue/project.json").lineups })
  : async () => buildModel(readTickets(ROOT));

let good = null, at = 0, failed = false, pending = null;
function issues() {
  if (Date.now() - at < ttl * 1000 && (good || failed)) return Promise.resolve();
  return pending ??= load().then(r => ({ ...withSchedule(r, readSchedule(ROOT)[SCHEDULE_PATH]), quality: readQuality(ROOT), trace: readTrace(ROOT) })).then(r => {
    good = { ...r, version: createHash("sha1").update(JSON.stringify(r)).digest("hex").slice(0, 12) };
    failed = false;
  }, e => {
    failed = true;
    console.error(new Date().toISOString(), e.message);   // 자세한 내용은 서버 로그에만 남긴다
  }).finally(() => { at = Date.now(); pending = null; });
}

const send = (res, status, type, body, extra) => res.writeHead(status, { "Content-Type": type, "Cache-Control": "no-cache", "X-Content-Type-Options": "nosniff", ...extra }).end(body);

createServer(async (req, res) => {
  try {
    if (req.method !== "GET" && req.method !== "HEAD") return send(res, 405, TYPES[".json"], '{"error":"method not allowed"}');
    const path = decodeURIComponent(new URL(req.url, "http://x").pathname);
    if (path === "/data/source.json") return send(res, 200, TYPES[".json"], JSON.stringify({ type: "api", url: "api/issues", interval_s: ttl }));
    if (path === "/api/issues") {
      await issues();
      if (!good) return send(res, 502, TYPES[".json"], '{"error":"이슈를 읽을 수 없습니다"}');
      const etag = `"${good.version}${failed ? "-stale" : ""}"`;
      if (req.headers["if-none-match"] === etag) return res.writeHead(304, { ETag: etag }).end();
      return send(res, 200, TYPES[".json"], JSON.stringify({ ...good, stale: failed }), { ETag: etag });
    }
    const file = normalize(join(SITE, path.endsWith("/") ? path + "index.html" : path));
    if (!file.startsWith(SITE.replace(/[\\/]$/, "") + sep)) return send(res, 404, "text/plain", "not found");
    send(res, 200, TYPES[extname(file)] || "application/octet-stream", await readFile(file));
  } catch (e) {
    const missing = ["ENOENT", "EISDIR"].includes(e.code) || e instanceof URIError;
    if (!missing) console.error(e);
    send(res, missing ? 404 : 500, "text/plain", missing ? "not found" : "error");
  }
}).listen(port, host, () => console.log(`http://${host}:${port} (${set ? "Jira" : "issue 폴더"}, ${ttl}초 캐시)`));
