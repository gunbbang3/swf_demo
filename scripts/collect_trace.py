#!/usr/bin/env python3
"""sphinx-needs가 만든 needs.json과 소스를 읽어 추적성 화면의 trace.json을 만든다.

  sphinx-build -W --keep-going -b html monorepo site/docs
  python3 scripts/collect_trace.py

needs.json에는 표식이 있는 코드와 테스트만 들어 있으므로, 표식이 아예 없는 함수는
소스를 직접 파싱해서 찾는다. 누락 판정은 화면(site/trace.js)이 한다.
"""
import argparse, csv, datetime as dt, glob, json, os, re, subprocess, sys

import tree_sitter, tree_sitter_cpp

LINK = re.compile(r"^(\w+)(?:\[fp\.startswith\(['\"]([0-9a-f]+)['\"]\)\])?$")
SOURCE = re.compile(r"/blob/[^/]+/(.+)#L(\d+)$")
SIDES = {"src": "code", "test": "tests"}
PARSER = tree_sitter.Parser(tree_sitter.Language(tree_sitter_cpp.language()))


def functions(path, side):
    """추적 대상 함수의 (시작 줄, 이름). 코드는 외부에 공개된 함수, 테스트는 test로 시작하는 함수만 본다."""
    out, stack = [], [PARSER.parse(open(path, "rb").read()).root_node]
    while stack:
        node = stack.pop()
        if node.type != "function_definition":
            stack += node.children
            continue
        decl = node.child_by_field_name("declarator")
        while decl is not None and decl.type != "function_declarator":
            decl = decl.child_by_field_name("declarator")
        if decl is None:
            continue
        name = decl.child_by_field_name("declarator").text.decode()
        static = any(c.type == "storage_class_specifier" and c.text == b"static" for c in node.children)
        if name.lower().startswith("test") if side == "tests" else not static and name != "main":
            out.append((node.start_point[0] + 1, name))
    return sorted(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--needs", default="site/docs/needs.json")
    ap.add_argument("--root", default="monorepo")
    ap.add_argument("--catalog", default="site/data/catalog.json")
    ap.add_argument("--history", default="traceability/history.csv")
    ap.add_argument("--out", default="site/data/trace.json")
    a = ap.parse_args()

    doc = json.load(open(a.needs, encoding="utf-8"))
    needs = doc["versions"][doc["current_version"]]["needs"]
    known = {m["p"] for m in json.load(open(a.catalog, encoding="utf-8"))["modules"]}
    commit = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()
    errors, modules = [], {}

    funcs = {}  # 파일 -> [(줄, 함수 이름)]
    for p in sorted(known):
        for sub, side in SIDES.items():
            for path in sorted(glob.glob(f"{a.root}/{p[2:]}/{sub}/**/*.*", recursive=True)):
                if path.endswith((".c", ".cc", ".cpp")):
                    funcs[path] = functions(path, side)
    tagged = set()

    def links(need, field):
        out = []
        for link in need.get(field, []):
            m = LINK.match(link)
            if m:
                out.append({"id": m[1], "ver": m[2] or ""})
            else:
                errors.append(f"{need['id']}: 링크는 ID[fp.startswith('지문')] 형식이어야 합니다: {link}")
        return out

    for n in needs.values():
        p = "//" + n["docname"].split("/docs/")[0]
        if p not in known:
            errors.append(f"{n['id']}: SW 카탈로그에 없는 모듈입니다: {p}")
            continue
        m = modules.setdefault(p, {"reqs": [], "code": [], "tests": [], "acts": [], "untagged": [], "history": []})
        page = f"{n['docname']}.html#{n['id']}"
        if n["type"] == "swreq":
            if "asil" not in n or n.get("status") not in ("draft", "approved", "obsolete"):
                errors.append(f"{n['id']}: asil과 status(draft, approved, obsolete)가 필요합니다")
                continue
            m["reqs"].append({"id": n["id"], "title": n["title"], "text": n.get("content", ""), "asil": n["asil"], "st": n["status"], "fp": n["fp"], "doc": page})
        elif n["type"] in ("impl", "test"):
            side, field = ("code", "implements") if n["type"] == "impl" else ("tests", "verifies")
            path, line = SOURCE.search(n["source"]).groups()
            # 표식 바로 다음에 시작하는 함수가 표식의 주인이다
            name = next((f for at, f in funcs.get(path, []) if at >= int(line)), None)
            tagged.add((path, name))
            item = {"id": n["id"], "title": n["title"], "at": f"{path}:{name or 'L' + line}", "url": n["source"], "links": links(n, field)}
            if side == "tests":
                item["suite"] = f"{p}:{os.path.splitext(os.path.basename(path))[0]}"
            m[side].append(item)
        elif n["type"] == "action":
            to, st, note = n.get("resolves", []), n.get("status"), n.get("content", "")
            if len(to) != 1 or "gap" not in n or st not in ("open", "waived"):
                errors.append(f"{n['id']}: resolves 하나, gap, status(open, waived)가 필요합니다")
            elif st == "waived" and not note:
                errors.append(f"{n['id']}: 예외 승인(waived)에는 본문에 사유를 적어야 합니다")
            else:
                m["acts"].append({"id": n["id"], "to": to[0], "gap": n["gap"], "st": st, "note": note, "doc": page,
                                  **{k: n.get(k) or None for k in ("assignee", "due", "ticket")}})

    for path, fs in funcs.items():
        p = "//" + re.split(r"/(?:src|test)/", path[len(a.root) + 1:])[0]
        for line, name in fs:
            if p in modules and (path, name) not in tagged:
                modules[p]["untagged"].append({"side": SIDES[path[len(a.root) + len(p):].split("/")[0]], "at": f"{path}:{name}", "line": line})
    for r in csv.DictReader(open(a.history, encoding="utf-8")):
        if r["module"] in modules:
            modules[r["module"]]["history"].append({"date": r["date"], "reqs": int(r["requirements"]), "traced": int(r["traced"]), "gaps": int(r["gaps"])})

    if errors:
        sys.exit("추적성 데이터 오류:\n  " + "\n  ".join(errors))
    now = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
    with open(a.out, "w", encoding="utf-8") as f:
        json.dump({"generated": now, "commit": commit, "modules": modules}, f, ensure_ascii=False, separators=(",", ":"))
    total = lambda k: sum(len(m[k]) for m in modules.values())
    print(f"trace: 모듈 {len(modules)}개, 요구사항 {total('reqs')}개, 코드 {total('code')}개, 단위테스트 {total('tests')}개, 표식 없는 함수 {total('untagged')}개 -> {a.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
