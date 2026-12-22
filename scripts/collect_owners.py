#!/usr/bin/env python3
"""디렉토리별 OWNERS 파일을 읽어 SW 카탈로그(catalog.json)를 만든다.

모듈 = 메타데이터(# DOMAIN:)가 있는 OWNERS 파일을 가진 디렉토리.
OWNERS 문법(Chromium 방식 가정):
  - 한 줄에 owner id 하나 (위에서부터 1차 담당)
  - set noparent        상위 디렉토리 owner를 상속하지 않음
  - per-file GLOB=ID    특정 파일만 다른 owner
  - file://PATH         다른 OWNERS 파일 포함
  - # KEY: VALUE        대시보드용 메타데이터 (DOMAIN, TEAM, ASIL, NAME, LINEUP)
                        LINEUP은 issue/project.json의 lineups id. 여러 개면 쉼표로 나눈다

활동 정보(30일 CL 수, owner 마지막 CL)는 VCS 로그에서 계산한다.
Perforce에서는 `p4 changes`로, 이 샘플 저장소에서는 `git log`로 대체한다.
"""
import argparse, datetime as dt, json, os, re, subprocess, sys

META = re.compile(r"^#\s*([A-Z_]+)\s*:\s*(.+?)\s*$")
RULE = re.compile(r"^\s*(cc_\w+|py_\w+|java_\w+|sh_\w+|genrule|filegroup|\w+_test|\w+_library|\w+_binary)\s*\(", re.M)


def parse_owners(path, root, seen=None):
    seen = seen or set()
    out = {"owners": [], "noparent": False, "per_file": [], "meta": {}}
    if path in seen or not os.path.exists(path):
        return out
    seen.add(path)
    for raw in open(path, encoding="utf-8"):
        line = raw.strip()
        if not line:
            continue
        m = META.match(line)
        if m:
            out["meta"][m.group(1).lower()] = m.group(2)
            continue
        if line.startswith("#"):
            continue
        if line == "set noparent":
            out["noparent"] = True
        elif line.startswith("per-file "):
            glob, _, who = line[9:].partition("=")
            out["per_file"].append({"glob": glob.strip(), "owners": [w.strip() for w in who.split(",") if w.strip()]})
        elif line.startswith("file://"):
            inc = parse_owners(os.path.join(root, line[7:].lstrip("/")), root, seen)
            out["owners"] += [o for o in inc["owners"] if o not in out["owners"]]
        elif line not in out["owners"]:
            out["owners"].append(line)
    return out


def inherited(rel, root, cache):
    """상위 디렉토리에서 상속되는 owner 목록 (noparent를 만나면 멈춤)."""
    res, parts = [], rel.split("/")
    for i in range(len(parts) - 1, -1, -1):
        d = "/".join(parts[:i])
        p = os.path.join(root, d, "OWNERS")
        if p not in cache:
            cache[p] = parse_owners(p, root)
        o = cache[p]
        res += [x for x in o["owners"] if x not in res]
        if o["noparent"]:
            break
    return res


def vcs(cmd, cwd):
    try:
        return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, check=True).stdout
    except Exception:
        return ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default="monorepo")
    ap.add_argument("--out", default="site/data/catalog.json")
    ap.add_argument("--project", default="issue/project.json")
    ap.add_argument("--days", type=int, default=30)
    a = ap.parse_args()
    root = os.path.abspath(a.root)
    people = json.load(open(os.path.join(root, "people.json"), encoding="utf-8"))["people"]
    lineups = {l["id"] for l in json.load(open(a.project, encoding="utf-8")).get("lineups", [])}
    cache, modules = {}, []
    since = (dt.date.today() - dt.timedelta(days=a.days)).isoformat()
    for d, _, files in sorted(os.walk(root)):
        if "OWNERS" not in files or d == root:
            continue
        o = parse_owners(os.path.join(d, "OWNERS"), root)
        cache[os.path.join(d, "OWNERS")] = o
        if "domain" not in o["meta"]:
            continue  # 도메인 리드용 OWNERS 등 모듈이 아닌 디렉토리
        rel = os.path.relpath(d, root).replace(os.sep, "/")
        inh = [] if o["noparent"] else [x for x in inherited(rel, root, cache) if x not in o["owners"]]
        lu = [x.strip() for x in o["meta"].get("lineup", "").split(",") if x.strip()]
        if set(lu) - lineups:
            sys.exit(f"{d}/OWNERS: LINEUP {', '.join(sorted(set(lu) - lineups))}가 {a.project}에 없습니다")
        build = os.path.join(d, "BUILD.bazel")
        targets = len(RULE.findall(open(build, encoding="utf-8").read())) if os.path.exists(build) else 0
        cl = len([l for l in vcs(["git", "log", f"--since={since}", "--format=%H", "--", d], root).splitlines() if l])
        modules.append({
            "p": "//" + rel, "n": o["meta"].get("name", rel.split("/")[-1]),
            "dom": o["meta"].get("domain", ""), "team": o["meta"].get("team", ""),
            "asil": o["meta"].get("asil", "QM"), "lu": lu, "o": o["owners"], "inh": inh,
            "per_file": o["per_file"], "tg": targets, "cl": cl,
        })
    # owner 활동: VCS 로그의 마지막 커밋. 샘플 인물은 커밋이 없으므로 people.json의 샘플 값을 쓴다
    out_people = {}
    for pid, p in people.items():
        ts = vcs(["git", "log", "-1", "--format=%ct", f"--author={p.get('email', pid)}"], root).strip()
        last = (dt.datetime.now() - dt.datetime.fromtimestamp(int(ts))).days if ts else p.get("sample_last_cl_days")
        out_people[pid] = {"n": p["name"], "team": p["team"], "last": last,
                           "last_src": "vcs" if ts else "sample"}
    data = {"source": "OWNERS", "generated": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
            "people": out_people, "modules": modules}
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    json.dump(data, open(a.out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"catalog: {len(modules)} modules, {len(out_people)} people -> {a.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
