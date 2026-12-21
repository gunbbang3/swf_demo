#!/usr/bin/env python3
"""Jira Cloud에서 배포 task 계층을 읽어 대시보드용 jira.json을 만든다.

계층:
  배포 task --contains--> CR epic      --parent--> SW 개발 task
           --contains--> smoketest epic --parent--> 통합검증 task (nightly 1회 = 1개)

환경 변수:
  JIRA_BASE_URL   예: https://your-site.atlassian.net
  JIRA_EMAIL      API 토큰 소유자 이메일
  JIRA_API_TOKEN  https://id.atlassian.com/manage-profile/security/api-tokens
환경 변수가 없으면 --sample 로 seed/sample.json을 그대로 내보낸다.
"""
import argparse, base64, datetime as dt, json, os, re, sys, urllib.request, urllib.error

FIELDS = ["summary", "issuetype", "status", "labels", "duedate", "created", "updated",
          "statuscategorychangedate", "resolutiondate", "issuelinks", "parent", "description", "components"]


class Jira:
    def __init__(self, base, email, token):
        self.base = base.rstrip("/")
        self.auth = "Basic " + base64.b64encode(f"{email}:{token}".encode()).decode()

    def call(self, method, path, body=None):
        req = urllib.request.Request(self.base + path, method=method,
                                     data=json.dumps(body).encode() if body is not None else None,
                                     headers={"Authorization": self.auth, "Accept": "application/json",
                                              "Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                t = r.read().decode()
                return json.loads(t) if t else {}
        except urllib.error.HTTPError as e:
            sys.exit(f"Jira {method} {path} -> {e.code}: {e.read().decode()[:500]}")

    def search(self, jql, fields):
        out, token = [], None
        while True:
            body = {"jql": jql, "fields": fields, "maxResults": 100}
            if token:
                body["nextPageToken"] = token
            r = self.call("POST", "/rest/api/3/search/jql", body)
            out += r.get("issues", [])
            token = r.get("nextPageToken")
            if not token or r.get("isLast", True):
                return out


def adf_text(node):
    """Atlassian Document Format -> 줄 단위 텍스트."""
    if node is None:
        return ""
    if isinstance(node, str):
        return node
    if node.get("type") == "text":
        return node.get("text", "")
    inner = "".join(adf_text(c) for c in node.get("content", []))
    return inner + ("\n" if node.get("type") in ("paragraph", "heading", "listItem", "codeBlock") else "")


def kv(text):
    res = {}
    for line in text.splitlines():
        m = re.match(r"^\s*([a-z_]+)\s*:\s*(.+?)\s*$", line)
        if m:
            res[m.group(1)] = m.group(2)
    return res


def lab(labels, prefix):
    for l in labels:
        if l.startswith(prefix):
            return l[len(prefix):]
    return None


def pdate(s):
    return dt.date.fromisoformat(s[:10]) if s else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default="config/jira.json")
    ap.add_argument("--out", default="site/data/jira.json")
    ap.add_argument("--sample", action="store_true", help="Jira 없이 seed/sample.json을 내보냄")
    a = ap.parse_args()
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    env = {k: os.environ.get(k) for k in ("JIRA_BASE_URL", "JIRA_EMAIL", "JIRA_API_TOKEN")}
    if a.sample or not all(env.values()):
        s = json.load(open("seed/sample.json", encoding="utf-8"))
        out = {"source": "sample", "generated": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
               "asOf": s["asOf"], "releases": s["releases"], "epics": s["epics"], "modcr": s["catalog"]["modcr"]}
        json.dump(out, open(a.out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print("jira: JIRA_* 환경 변수가 없어 샘플 데이터를 썼습니다", file=sys.stderr)
        return

    C = json.load(open(a.config, encoding="utf-8"))
    P, SBS = C["label_prefix"], C["stage_by_status"]
    J = Jira(env["JIRA_BASE_URL"], env["JIRA_EMAIL"], env["JIRA_API_TOKEN"])
    pf = C.get("points_field")
    q = lambda k: C["jql"][k].format(project=C["project"])
    fields = FIELDS + ([pf] if pf else [])
    tz = dt.timezone(dt.timedelta(hours=C.get("timezone_offset_hours", 0)))
    today = dt.datetime.now(tz).date()

    rel_issues = J.search(q("release"), fields)
    epics_raw = {i["key"]: i for i in J.search(q("cr_epic"), fields)}
    smoke_raw = {i["key"]: i for i in J.search(q("smoke_epic"), fields)}
    dev = J.search(q("dev_task"), fields)
    itv = J.search(q("itv_task"), fields)

    def contained(issue):
        keys = []
        for l in issue["fields"].get("issuelinks", []):
            t = l["type"]
            if "outwardIssue" in l and (t.get("outward") in C["contains_link"] or t.get("name") in C["contains_link"]):
                keys.append(l["outwardIssue"]["key"])
        return keys

    def points(f):
        v = f.get(pf) if pf else None
        if isinstance(v, (int, float)):
            return v
        p = lab(f["labels"], P["points"])
        return float(p) if p else 1

    def state(f):
        cat = f["status"]["statusCategory"]["key"]
        return "done" if cat == "done" else "doing" if cat == "indeterminate" else "todo"

    tasks_by_epic = {}
    for t in dev:
        f = t["fields"]
        par = (f.get("parent") or {}).get("key")
        if not par:
            continue
        pt = points(f)
        tasks_by_epic.setdefault(par, []).append({
            "key": t["key"], "title": f["summary"], "pt": pt, "st": state(f),
            "done": pt if state(f) == "done" else 0, "resolved": (f.get("resolutiondate") or "")[:10]})

    runs_by_epic = {}
    for t in itv:
        f = t["fields"]
        par = (f.get("parent") or {}).get("key")
        if not par:
            continue
        d = kv(adf_text(f.get("description")))
        res = (d.get("result") or lab(f["labels"], "result:") or "").lower()
        runs_by_epic.setdefault(par, []).append({
            "key": t["key"], "date": d.get("date") or f["created"][:10],
            "res": "fail" if res.startswith("f") else "pass",
            "passed": int(d.get("passed", 0)), "total": int(d.get("total", 0)),
            "crs": int(d.get("crs", 0)), "cl": d.get("cl", ""), "dur": float(d.get("duration_h", 0)),
            "cause": d.get("cause", "")})

    epic_rel = {}
    releases = []
    for r in rel_issues:
        f = r["fields"]
        keys = contained(r)
        sm = next((k for k in keys if k in smoke_raw), None)
        for k in keys:
            if k in epics_raw:
                epic_rel[k] = r["key"]
        done_recent = sum(t["done"] for k in keys for t in tasks_by_epic.get(k, [])
                          if t["resolved"] and (today - pdate(t["resolved"])).days <= 28)
        vel = lab(f["labels"], P["velocity"])
        releases.append({
            "key": r["key"], "name": f["summary"], "domain": lab(f["labels"], P["domain"]) or "",
            "target": f.get("duedate") or today.isoformat(),
            "vel": float(vel) if vel else max(done_recent / 4, 1),
            "smoke": {"key": sm, "runs": runs_by_epic.get(sm, [])} if sm else None})

    epics = []
    for k, e in epics_raw.items():
        f = e["fields"]
        L = f["labels"]
        st_l = lab(L, P["stage"])
        stage = C["stages"].index(st_l) if st_l in C["stages"] else SBS.get(f["status"]["name"], 5 if state(f) == "done" else 0)
        ts = tasks_by_epic.get(k, [])
        since = pdate(lab(L, P["stage_since"]) or f.get("statuscategorychangedate") or f["created"])
        epics.append({
            "key": k, "title": f["summary"], "team": lab(L, P["team"]) or (f["components"][0]["name"] if f["components"] else ""),
            "rel": epic_rel.get(k), "st": stage, "done": sum(t["done"] for t in ts), "total": sum(t["pt"] for t in ts),
            "age": (today - since).days if stage < 5 else 0, "idle": (today - pdate(f["updated"])).days,
            "ci": lab(L, P["ci"]) or "none", "asil": (lab(L, P["asil"]) or "QM").upper(),
            "blk": "차단됨" if "blocked" in L else None, "mod": lab(L, P["module"]),
            "tasks": [{k2: v for k2, v in t.items() if k2 != "resolved"} for t in ts]})
    modcr = {e["key"]: "//" + e["mod"] for e in epics if e.get("mod")}
    out = {"source": "jira", "site": env["JIRA_BASE_URL"], "generated": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
           "asOf": today.isoformat(), "releases": releases, "epics": epics, "modcr": modcr}
    json.dump(out, open(a.out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"jira: {len(releases)} releases, {len(epics)} CR epics, {len(dev)} dev tasks, {len(itv)} itv tasks -> {a.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
