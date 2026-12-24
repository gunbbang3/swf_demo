#!/usr/bin/env python3
"""StrictDoc 빌드에서 나온 요구사항, 함수, 연결을 화면의 sdoc.json으로 바꾼다.

  strictdoc export monorepo --config monorepo/strictdoc_config.py --formats html --output-dir site/sdoc
  python3 scripts/collect_sdoc.py

형식은 trace.json과 같다. 누락 판정은 두 결과 모두 화면(site/trace.js)이 한다.
"""
import argparse, datetime as dt, json, os, re, subprocess, sys

SIDES = {"src": ("code", "Implementation"), "test": ("tests", "Verification")}
TITLE = re.compile(r"@test ([^,]+),")


def test_title(path, line):
    """함수 위 주석의 @test 제목. quality/의 실패한 테스트가 이 제목으로 적혀 있다."""
    lines = open(path, encoding="utf-8").read().splitlines()
    i = line - 2
    while i >= 0 and lines[i].startswith("//"):
        if m := TITLE.search(lines[i]):
            return m[1].strip()
        i -= 1
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--links", default="monorepo/_build/strictdoc-links.json")
    ap.add_argument("--root", default="monorepo")
    ap.add_argument("--catalog", default="site/data/catalog.json")
    ap.add_argument("--out", default="site/data/sdoc.json")
    a = ap.parse_args()

    raw = json.load(open(a.links, encoding="utf-8"))
    known = {m["p"] for m in json.load(open(a.catalog, encoding="utf-8"))["modules"]}
    commit = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()
    errors, modules = [], {}

    for n in raw["nodes"]:
        p, uid = "//" + n["file"].split("/docs/")[0], n["UID"]
        if p not in known:
            errors.append(f"{uid}: SW 카탈로그에 없는 모듈입니다: {p}")
            continue
        m = modules.setdefault(p, {"reqs": [], "code": [], "tests": [], "acts": [], "untagged": [], "history": []})
        doc = f"{n['page']}#{uid}"
        if n["type"] == "REQUIREMENT":
            m["reqs"].append({"id": uid, "title": n["TITLE"], "text": n["STATEMENT"].strip(), "asil": n["ASIL"], "st": n["STATUS"], "doc": doc})
            continue
        note = n.get("STATEMENT", "").strip()
        if len(n["parents"]) != 1:
            errors.append(f"{uid}: 조치 대상 요구사항(Parent, Resolves)이 하나 있어야 합니다")
        elif n["STATUS"] == "waived" and not note:
            errors.append(f"{uid}: 예외 승인(waived)에는 STATEMENT에 사유를 적어야 합니다")
        else:
            m["acts"].append({"id": uid, "to": n["parents"][0], "gap": n["GAP"], "st": n["STATUS"], "note": note, "doc": doc,
                              "assignee": n.get("ASSIGNEE"), "due": n.get("DUE"), "ticket": n.get("TICKET")})

    for f in raw["functions"]:
        module, sub = re.match(r"(.+?)/(src|test)/", f["file"]).groups()
        side, role = SIDES[sub]
        m, path = modules.get("//" + module), f"{a.root}/{f['file']}"
        at = f"{path}:{f['name']}"
        for uid, r in f["links"]:
            if r != role:
                errors.append(f"{at}: {sub} 폴더의 @relation({uid})에는 role={role}이 필요합니다")
        if f["links"]:
            if m is None:
                errors.append(f"{at}: 이 모듈에는 요구사항 문서가 없습니다")
                continue
            page = f"_source_files/{f['file']}.html#{f['links'][0][0]}#{f['line']}#{f['end']}"
            item = {"id": None, "title": f["name"], "at": at, "doc": page, "links": [{"id": uid} for uid, _ in f["links"]]}
            if side == "tests":
                item["title"] = test_title(path, f["line"]) or f["name"]
                item["suite"] = f"//{module}:{os.path.splitext(os.path.basename(path))[0]}"
            m[side].append(item)
        # 코드는 외부에 공개된 함수, 테스트는 test로 시작하는 함수만 추적 대상이다
        elif m and (f["name"].lower().startswith("test") if side == "tests" else f["public"] and f["name"] != "main"):
            m["untagged"].append({"side": side, "at": at, "line": f["line"]})

    if errors:
        sys.exit("StrictDoc 추적성 데이터 오류:\n  " + "\n  ".join(errors))
    now = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
    with open(a.out, "w", encoding="utf-8") as f:
        json.dump({"generated": now, "commit": commit, "docs": "sdoc/html/", "file": "requirements.sdoc", "modules": modules}, f, ensure_ascii=False, separators=(",", ":"))
    total = lambda k: sum(len(m[k]) for m in modules.values())
    print(f"sdoc: 모듈 {len(modules)}개, 요구사항 {total('reqs')}개, 코드 {total('code')}개, 단위테스트 {total('tests')}개, 표식 없는 함수 {total('untagged')}개 -> {a.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
