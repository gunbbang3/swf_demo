#!/usr/bin/env python3
"""issue/ 폴더의 Markdown 티켓을 읽어 대시보드용 issues.json을 만든다.

Jira 대신 쓰는 티켓 저장소다. 파일 하나가 티켓 하나이고, 맨 위 --- 사이의
필드만 읽는다(본문은 사람이 읽는 설명). 형식은 issue/README.md에 있다.

  배포 task --contains--> CR epic        <--parent-- SW 개발 task
           --contains--> Smoketest epic <--parent-- 통합검증 task

없는 티켓을 가리키거나 필수 필드가 빠지면 오류로 끝난다.
"""
import argparse
import datetime as dt
import json
import os
import sys

RELEASE, CR, SMOKE, DEV, ITV = "배포 task", "CR epic", "Smoketest epic", "SW 개발 task", "통합검증 task"
STAGES = ["Backlog", "분석", "개발", "리뷰", "검증", "완료"]
TASK_STATE = {"할 일": "todo", "진행 중": "doing", "완료": "done"}
REQUIRED = {
    RELEASE: ["summary", "status", "due"],
    CR: ["summary", "status", "status_since", "updated", "team"],
    SMOKE: ["summary", "status"],
    DEV: ["summary", "status", "parent", "points"],
    ITV: ["summary", "status", "parent", "date", "result", "passed", "total"],
}
LISTS = {"contains", "included"}
DATES = {"due", "status_since", "updated", "created", "resolved", "date"}
NUMBERS = {"points", "velocity", "passed", "total", "duration_h"}
THROUGHPUT_DAYS = 28


def num(v):
    f = float(v)
    return int(f) if f.is_integer() else f


def parse(path, errors):
    lines = open(path, encoding="utf-8").read().splitlines()
    if not lines or lines[0].strip() != "---" or "---" not in [x.strip() for x in lines[1:]]:
        errors.append(f"{path}: --- 로 감싼 필드가 없습니다")
        return None
    f = {}
    for line in lines[1:]:
        if line.strip() == "---":
            break
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        k, sep, v = line.partition(":")
        k, v = k.strip(), v.strip()
        if not sep:
            errors.append(f"{path}: 읽을 수 없는 줄: {line}")
        elif k in LISTS:
            f[k] = [x.strip() for x in v.strip("[]").split(",") if x.strip()]
        elif v:
            try:
                if k in DATES:
                    dt.date.fromisoformat(v)
                f[k] = num(v) if k in NUMBERS else v
            except ValueError:
                errors.append(f"{path}: {k} 값이 잘못됐습니다: {v}")
    return f


def load(root):
    errors, issues = [], {}
    for d, _, files in sorted(os.walk(root)):
        for name in sorted(files):
            if not name.endswith(".md") or name == "README.md":
                continue
            path = os.path.join(d, name)
            f = parse(path, errors)
            if f is None:
                continue
            key, typ = f.get("key"), f.get("type")
            if key != name[:-3]:
                errors.append(f"{path}: key({key})가 파일 이름과 다릅니다")
                continue
            if key in issues:
                errors.append(f"{path}: {key}가 {issues[key]['path']}에도 있습니다")
                continue
            if typ not in REQUIRED:
                errors.append(f"{path}: 알 수 없는 type: {typ}")
                continue
            errors += [f"{path}: 필수 필드 {k}가 없습니다" for k in REQUIRED[typ] if k not in f]
            allowed = STAGES if typ == CR else TASK_STATE
            if f.get("status") not in allowed:
                errors.append(f"{path}: status는 {', '.join(allowed)} 중 하나여야 합니다: {f.get('status')}")
            if typ == ITV and f.get("result") not in ("pass", "fail"):
                errors.append(f"{path}: result는 pass 또는 fail이어야 합니다")
            f["path"] = path.replace(os.sep, "/")
            issues[key] = f

    owner = {}
    for key, f in issues.items():
        if f["type"] in (DEV, ITV):
            want = CR if f["type"] == DEV else SMOKE
            if issues.get(f.get("parent"), {}).get("type") != want:
                errors.append(f"{f['path']}: parent {f.get('parent')}가 {want}이 아닙니다")
        for c in f.get("contains", []):
            if issues.get(c, {}).get("type") not in (CR, SMOKE):
                errors.append(f"{f['path']}: contains의 {c}가 CR epic이나 Smoketest epic이 아닙니다")
            elif c in owner:
                errors.append(f"{f['path']}: {c}가 {owner[c]}에도 연결돼 있습니다")
            owner[c] = key
        for c in f.get("included", []):
            if issues.get(c, {}).get("type") != CR:
                errors.append(f"{f['path']}: included의 {c}가 CR epic이 아닙니다")
    if errors:
        sys.exit("issue 폴더에 오류가 있습니다:\n  " + "\n  ".join(errors))
    return issues, owner


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default="issue")
    ap.add_argument("--out", default="site/data/issues.json")
    a = ap.parse_args()
    issues, owner = load(a.root)
    conf = json.load(open(os.path.join(a.root, "project.json"), encoding="utf-8"))
    tz = dt.timezone(dt.timedelta(hours=conf.get("timezone_offset_hours", 0)))
    as_of = dt.date.fromisoformat(conf["as_of"]) if conf.get("as_of") else dt.datetime.now(tz).date()
    days = lambda s: max((as_of - dt.date.fromisoformat(s)).days, 0)
    of = lambda t: [f for f in issues.values() if f["type"] == t]
    # GitHub Actions 안에서는 티켓 원본으로 가는 링크를 붙인다
    repo = os.environ.get("GITHUB_REPOSITORY")
    base = f"https://github.com/{repo}/blob/{os.environ.get('GITHUB_REF_NAME', 'main')}/" if repo else ""

    tasks, runs = {}, {}
    for t in of(DEV):
        st = TASK_STATE[t["status"]]
        tasks.setdefault(t["parent"], []).append({
            "key": t["key"], "title": t["summary"], "pt": t["points"], "st": st,
            "done": t["points"] if st == "done" else 0})
    for t in of(ITV):
        runs.setdefault(t["parent"], []).append({
            "key": t["key"], "date": t["date"], "res": t["result"], "passed": t["passed"], "total": t["total"],
            "crs": len(t.get("included", [])), "cl": t.get("cl", ""), "dur": t.get("duration_h", 0),
            "cause": t.get("cause", "")})

    releases = []
    for r in of(RELEASE):
        if r["status"] == "완료":
            continue
        smoke = [c for c in r.get("contains", []) if issues[c]["type"] == SMOKE]
        if len(smoke) != 1:
            print(f"규칙 위반: {r['key']}의 smoketest epic이 {len(smoke)}개입니다 (1개여야 함)", file=sys.stderr)
        releases.append({
            "key": r["key"], "name": r["summary"], "domain": r.get("domain", ""), "target": r["due"],
            "vel": r.get("velocity"), "smoke": {"key": smoke[0], "runs": runs.get(smoke[0], [])} if smoke else None})

    epics, throughput = [], {}
    for e in of(CR):
        ts, st = tasks.get(e["key"], []), STAGES.index(e["status"])
        throughput.setdefault(e["team"], 0)
        if st == 5 and e.get("resolved") and days(e["resolved"]) <= THROUGHPUT_DAYS:
            throughput[e["team"]] += 1
        epics.append({
            "key": e["key"], "title": e["summary"], "team": e["team"], "rel": owner.get(e["key"]), "st": st,
            "done": sum(t["done"] for t in ts), "total": sum(t["pt"] for t in ts),
            "age": days(e["status_since"]) if st < 5 else 0, "idle": days(e["updated"]),
            "ci": e.get("ci", "none"), "asil": e.get("asil", "QM"), "blk": e.get("blocked"), "tasks": ts})

    out = {
        "source": "issue", "count": len(issues), "fixed_as_of": bool(conf.get("as_of")),
        "generated": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), "asOf": as_of.isoformat(),
        "releases": releases, "epics": epics, "throughput": throughput,
        "modcr": {e["key"]: e["module"] for e in of(CR) if e.get("module")},
        "urls": {k: base + f["path"] for k, f in issues.items()} if base else {},
    }
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    with open(a.out, "w", encoding="utf-8") as fp:
        json.dump(out, fp, ensure_ascii=False, indent=1)
    print(f"issue: 티켓 {len(issues)}개, 배포 task {len(releases)}개, CR epic {len(epics)}개 -> {a.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
