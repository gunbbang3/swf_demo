#!/usr/bin/env python3
"""표준 형식의 분석 리포트를 quality/modules/ 의 Markdown으로 바꾼다.

Buildkite nightly가 모듈마다 아래 파일을 만든 뒤 이 스크립트를 실행하고,
바뀐 Markdown을 submit하면 대시보드가 읽는다. 샘플 데이터도 이 스크립트로 만들었다.

  <리포트 폴더>/<모듈>/static-analysis.sarif   정적분석 (SARIF 2.1.0)
  <리포트 폴더>/<모듈>/test.xml                단위테스트 (JUnit XML, bazel test)
  <리포트 폴더>/<모듈>/coverage.dat            커버리지 (LCOV, bazel coverage)

이미 있는 Markdown의 이력은 유지하고 오늘 줄만 더한다.
사용: python3 scripts/import_quality.py <리포트 폴더>
"""
import argparse, datetime as dt, json, os, re, sys
import xml.etree.ElementTree as ET

HISTORY_DAYS = 60
REPORTS = ("static-analysis.sarif", "test.xml", "coverage.dat")
LEVEL = {"error": "Mandatory", "warning": "Required", "note": "Advisory"}
# 커버리지 종류 -> (전체, 실행된 수)
COVER = {"statement": ("lines", "lines_hit"), "branch": ("branches", "branches_hit"), "mcdc": ("mcdc", "mcdc_hit")}
class BadReport(Exception):
    pass


def parse_time(s):
    t = dt.datetime.fromisoformat(s.replace("Z", "+00:00"))
    return t if t.tzinfo else t.replace(tzinfo=dt.timezone.utc)


def read_sarif(path):
    """위반 목록: (등급, 규칙, 내용, 위치, 상태)"""
    findings, times = [], []
    doc = json.load(open(path, encoding="utf-8"))
    for run in doc["runs"]:
        for inv in run.get("invocations", []):
            if inv.get("executionSuccessful") is False:
                raise BadReport("정적분석 실행이 실패한 리포트입니다")
            if inv.get("endTimeUtc"):
                times.append(parse_time(inv["endTimeUtc"]))
        for r in run.get("results", []):
            level = r.get("level", "warning")
            if r.get("baselineState") == "absent" or level == "none":
                continue  # 이미 해결됐거나 위반이 아닌 항목
            if level not in LEVEL:
                raise BadReport(f"알 수 없는 level: {level}")
            status = [s.get("status", "accepted") for s in r.get("suppressions", [])]
            state = ("deviation 승인" if status and all(s == "accepted" for s in status) else
                     "deviation 검토 중" if "underReview" in status else
                     "신규" if r.get("baselineState") == "new" else "기존")
            loc = (r.get("locations") or [{}])[0].get("physicalLocation", {})
            where = loc.get("artifactLocation", {}).get("uri", "")
            line = loc.get("region", {}).get("startLine")
            findings.append((LEVEL[level], r.get("ruleId", ""), r["message"].get("text", ""),
                             f"{where}:{line}" if line else where, state))
    if not times:
        raise BadReport("invocations.endTimeUtc가 없어 실행 시각을 알 수 없습니다")
    order = list(LEVEL.values())
    return sorted(findings, key=lambda f: order.index(f[0])), max(times)


def read_junit(path):
    out = {"tests": 0, "failed": 0, "skipped": 0, "time_s": 0.0}
    failures, times = [], []
    for suite in ET.parse(path).getroot().iter("testsuite"):
        if suite.get("timestamp"):
            times.append(parse_time(suite.get("timestamp")))
        for c in suite.findall("testcase"):
            out["tests"] += 1
            out["time_s"] += float(c.get("time") or 0)
            bad = c.find("failure") if c.find("failure") is not None else c.find("error")
            if bad is not None:
                out["failed"] += 1
                failures.append({"suite": suite.get("name", ""), "name": c.get("name", ""), "text": bad.get("message", "")})
            elif c.find("skipped") is not None:
                out["skipped"] += 1
    if not times:
        raise BadReport("testsuite의 timestamp가 없어 실행 시각을 알 수 없습니다")
    out["time_s"] = round(out["time_s"], 1)
    return out, failures, max(times)


def read_lcov(path):
    key = {"LF": "lines", "LH": "lines_hit", "BRF": "branches", "BRH": "branches_hit", "MCF": "mcdc", "MCH": "mcdc_hit"}
    out, files, cur = {k: 0 for k in key.values()}, [], None
    for raw in open(path, encoding="utf-8"):
        tag, _, val = raw.strip().partition(":")
        if tag == "SF":
            cur = {"file": val, **{k: 0 for k in key.values()}}
        elif tag in key:
            if cur is None:
                raise BadReport(f"SF 없이 {tag}가 나왔습니다")
            cur[key[tag]] = int(val)
        elif tag == "end_of_record" and cur:
            for found, hit in COVER.values():
                if cur[hit] > cur[found]:
                    raise BadReport(f"{cur['file']}: {hit}가 {found}보다 큽니다")
            for k in out:
                out[k] += cur[k]
            files.append(cur)
            cur = None
    if not out["lines"]:
        raise BadReport("측정한 줄이 없습니다")
    return out, files


def cell(v):
    return str(v).replace("|", "\\|").replace("\n", " ")


def table(head, rows):
    return ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)] + ["| " + " | ".join(map(cell, r)) + " |" for r in rows]


def ratio(c, key):
    found, hit = COVER[key]
    return f"{c[hit]}/{c[found]}" if c[found] else "-"


def markdown(module, name, day, findings, ut, failures, cov, files, history):
    count = lambda level: sum(f[0] == level and f[4] != "deviation 승인" for f in findings)
    state = lambda s: sum(f[4] == s for f in findings)
    new = sum(f[4] == "신규" and f[0] != "Advisory" for f in findings)
    history = {**history, day: [day, count("Mandatory"), count("Required"), count("Advisory"), new, state("deviation 승인"),
                                state("deviation 검토 중"), ut["tests"], ut["failed"], ut["skipped"], ut["time_s"], *(ratio(cov, k) for k in COVER)]}
    out = ["---", f"module: {module}", f"measured: {day}", "---", "", f"# {name}", "", "## 정적분석", ""]
    out += table(["등급", "규칙", "내용", "위치", "상태"], findings) if findings else ["위반이 없습니다."]
    out += ["", "## 단위테스트", ""] + table(["전체", "건너뜀", "시간(초)"], [[ut["tests"], ut["skipped"], ut["time_s"]]])
    out += ["", "## 실패한 테스트", ""]
    out += table(["테스트", "타깃", "내용"], [[f["name"], f["suite"], f["text"]] for f in failures]) if failures else ["실패가 없습니다."]
    out += ["", "## 커버리지", ""] + table(["파일", "구문", "분기", "MC/DC"], [[f["file"], *(ratio(f, k) for k in COVER)] for f in files])
    out += ["", "## 이력", ""] + table(["날짜", "Mandatory", "Required", "Advisory", "신규", "deviation 승인", "deviation 검토 중", "테스트", "실패",
                                        "건너뜀", "시간(초)", "구문", "분기", "MC/DC"], [history[d] for d in sorted(history)[-HISTORY_DAYS:]])
    return "\n".join(out) + "\n"


def read_history(path):
    if not os.path.exists(path):
        return {}
    rows = open(path, encoding="utf-8").read().partition("\n## 이력\n")[2].splitlines()
    cells = [[c.strip() for c in r.strip("| ").split("|")] for r in rows if re.match(r"\| \d{4}-", r)]
    return {c[0]: c for c in cells}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("reports")
    ap.add_argument("--out", default="quality/modules")
    ap.add_argument("--catalog", default="site/data/catalog.json")
    ap.add_argument("--project", default="issue/project.json")
    a = ap.parse_args()
    tz = dt.timezone(dt.timedelta(hours=json.load(open(a.project, encoding="utf-8")).get("timezone_offset_hours", 9)))
    names = {m["p"]: m["n"] for m in json.load(open(a.catalog, encoding="utf-8"))["modules"]}
    errors, done = [], {}
    for d, _, found in sorted(os.walk(a.reports)):
        if not any(f in REPORTS for f in found):
            continue
        rel = os.path.relpath(d, a.reports).replace(os.sep, "/")
        path = os.path.join(a.out, rel + ".md")
        step = ""
        try:
            if "//" + rel not in names:
                raise BadReport("SW 카탈로그에 없는 모듈입니다")
            missing = [f for f in REPORTS if f not in found]
            if missing:
                raise BadReport("없는 파일: " + ", ".join(missing))
            step = REPORTS[0]
            findings, t1 = read_sarif(os.path.join(d, step))
            step = REPORTS[1]
            ut, failures, t2 = read_junit(os.path.join(d, step))
            step = REPORTS[2]
            cov, files = read_lcov(os.path.join(d, step))
        except (BadReport, ValueError, KeyError, ET.ParseError) as e:
            errors.append(f"{os.path.join(d, step)}: {e if isinstance(e, BadReport) else f'형식 오류 ({e!r})'}")
            continue
        # 둘 중 오래된 시각을 쓰므로 일부만 갱신된 모듈도 드러난다
        day = min(t1, t2).astimezone(tz).date().isoformat()
        done[path] = markdown("//" + rel, names["//" + rel], day, findings, ut, failures, cov, files, read_history(path))
    if errors:
        sys.exit("품질 리포트 오류:\n" + "\n".join("  " + e for e in errors))
    for path, text in done.items():
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    print(f"quality: 모듈 {len(done)}개 -> {a.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
