// 이슈, 일정, 품질, 추적성 데이터를 화면이 열려 있는 동안 원본에서 직접 읽는다. 어디서 읽을지는 data/source.json이 정한다.
//   github  공개 저장소의 issue/, schedule/, quality/, traceability/ 폴더. 브라우저가 GitHub를 직접 조회한다.
//   api     server/server.mjs의 /api/issues. 서버가 Jira를 조회한다.
import { buildModel, isTicketPath } from "./tickets.js";
import { isQualityPath } from "./quality.js";
import { SCHEDULE_PATH, withSchedule } from "./schedule.js";
import { isTracePath } from "./trace.js";

const CACHE = "swf-tickets";
const wanted = p => isTicketPath(p) || p === "issue/project.json" || p === SCHEDULE_PATH || isQualityPath(p) || isTracePath(p);

async function get(url, opt) {
  let r;
  try {
    r = await fetch(url, opt);
  } catch {
    throw new Error("네트워크에 연결할 수 없습니다");
  }
  if (r.ok) return r;
  const reset = Number(r.headers.get("x-ratelimit-reset"));
  if ((r.status === 403 || r.status === 429) && r.headers.get("x-ratelimit-remaining") === "0" && reset)
    throw Object.assign(new Error("GitHub 조회 한도에 도달했습니다"), { retryAt: reset * 1000 });
  throw new Error(`조회 실패 (${r.status})`);
}

function github(src) {
  const api = `https://api.github.com/repos/${src.repo}`, raw = `https://raw.githubusercontent.com/${src.repo}`;
  const texts = new Map();   // 내용 해시(blob sha) -> 본문. 바뀐 파일만 다시 받기 위한 캐시
  let current = null;        // { commit, files: { 경로: blob sha } }
  const result = () => {
    const files = Object.fromEntries(Object.entries(current.files).map(([p, sha]) => [p, texts.get(sha)]));
    const pick = test => Object.fromEntries(Object.entries(files).filter(([p]) => test(p)));
    return { ...withSchedule(buildModel(files, { urlBase: `https://github.com/${src.repo}/blob/${src.branch}/` }), files[SCHEDULE_PATH]),
      quality: pick(isQualityPath), trace: pick(isTracePath), version: current.commit.slice(0, 7) };
  };
  const remember = (commit, files) => {
    for (const { sha, text } of Object.values(files)) texts.set(sha, text);
    return { commit, files: Object.fromEntries(Object.entries(files).map(([p, f]) => [p, f.sha])) };
  };
  return {
    every: 180e3,   // 로그인 없는 GitHub API는 IP마다 시간당 60회까지다
    async first() {
      const seed = await get("data/tickets.json", { cache: "no-cache" }).then(r => r.json());
      current = remember(seed.commit, seed.files);
      try {
        const c = JSON.parse(localStorage.getItem(CACHE));
        if (c?.repo === src.repo) remember(c.commit, c.files);
      } catch { /* 저장소를 못 쓰면 배포본에서 시작한다 */ }
      return result();
    },
    async refresh() {
      const head = await get(`${api}/commits/${src.branch}`, { cache: "no-cache" }).then(r => r.json());
      if (head.sha === current.commit) return null;
      const tree = await get(`${api}/git/trees/${head.commit.tree.sha}?recursive=1`).then(r => r.json());
      if (tree.truncated) throw new Error("저장소가 커서 파일 목록을 모두 받지 못했습니다");
      const list = tree.tree.filter(t => t.type === "blob" && wanted(t.path));
      const need = list.filter(t => !texts.has(t.sha));
      for (let i = 0; i < need.length; i += 12)
        await Promise.all(need.slice(i, i + 12).map(async t =>
          texts.set(t.sha, await get(`${raw}/${head.sha}/${t.path.split("/").map(encodeURIComponent).join("/")}`).then(r => r.text()))));
      const old = current.files;
      current = { commit: head.sha, files: Object.fromEntries(list.map(t => [t.path, t.sha])) };
      try {
        localStorage.setItem(CACHE, JSON.stringify({ repo: src.repo, commit: head.sha,
          files: Object.fromEntries(list.map(t => [t.path, { sha: t.sha, text: texts.get(t.sha) }])) }));
      } catch { /* 저장 공간이 없어도 동작에는 문제가 없다 */ }
      const changed = [...new Set([...Object.keys(old), ...Object.keys(current.files)])].filter(p => old[p] !== current.files[p]);
      return { ...result(), changed: changed.map(p => p.split("/").pop().replace(/\.md$/, "")) };
    },
  };
}

function api(src) {
  let last = "";
  const load = async () => {
    const r = await get(src.url, { cache: "no-cache" }).then(x => x.json());
    if (r.stale) throw new Error("Jira에 연결할 수 없습니다");
    return r;
  };
  return {
    every: (src.interval_s || 30) * 1000,
    async first() {
      const r = await get(src.url, { cache: "no-cache" }).then(x => x.json());
      last = r.version;
      return r;
    },
    async refresh() {
      const r = await load();
      if (r.version === last) return null;
      last = r.version;
      return r;
    },
  };
}

/** onData(result): 데이터가 왔을 때, onStatus({state, at, error}): 조회 상태가 바뀔 때 */
export async function connect(onData, onStatus) {
  const src = await get("data/source.json", { cache: "no-cache" }).then(r => r.json());
  const s = src.type === "api" ? api(src) : github(src);
  let busy = false, at = 0, notBefore = 0;
  const check = async (force, first) => {
    if (busy || (!force && (document.hidden || Date.now() < notBefore))) return;
    busy = true;
    onStatus({ state: "checking" });
    try {
      const r = await s.refresh();
      at = Date.now();
      notBefore = 0;
      if (r) onData(first ? { ...r, changed: [] } : r);
      onStatus({ state: "ok", at });
    } catch (e) {
      notBefore = e.retryAt || 0;
      onStatus({ state: "error", at, error: e.message, retryAt: e.retryAt });
    } finally {
      busy = false;
    }
  };
  onData(await s.first());
  document.addEventListener("visibilitychange", () => { if (!document.hidden && Date.now() - at > Math.min(s.every, 60e3)) check(); });
  setInterval(() => check(), s.every);
  await check(true, true);
  return { refresh: () => check(true) };
}
