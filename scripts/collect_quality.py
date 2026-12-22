#!/usr/bin/env python3
"""모듈별 품질 리포트를 읽어 SW 품질 탭의 quality.json을 만든다.

입력 (형식 설명: quality/README.md)
  quality/reports/<모듈>/static-analysis.sarif   정적분석 (SARIF 2.1.0)
  quality/reports/<모듈>/test.xml                단위테스트 (JUnit XML)
  quality/reports/<모듈>/coverage.dat            커버리지 (LCOV)
  quality/history.csv                            밤마다 모듈별 한 줄씩 쌓는 이력
  quality/gates.json                             ASIL별 품질 게이트 기준

모듈 목록과 ASIL은 catalog.json(collect_owners.py)에서 읽으므로 그 다음에 실행한다.
깨진 리포트나 카탈로그에 없는 모듈은 오류로 멈춘다. 리포트가 없거나 오래된 모듈은
"미측정"으로 표시한다.

--record 를 주면 읽은 최신 결과를 history.csv에 기록한다. nightly 잡에서 사용한다.
"""
import argparse, csv, datetime as dt, json, os, sys
import xml.etree.ElementTree as ET

REPORTS = ("static-analysis.sarif", "test.xml", "coverage.dat")
COLS = ("mandatory required advisory new deviations deviations_pending tests failed skipped time_s "
        "lines lines_hit branches branches_hit mcdc mcdc_hit").split()
LEVEL = {"error": "mandatory", "warning": "required", "note": "advisory"}
COVER = {"statement": ("lines", "lines_hit"), "branch": ("branches", "branches_hit"), "mcdc": ("mcdc", "mcdc_hit")}
LABEL = {"mandatory": "Mandatory 위반", "required": "Required 위반", "new": "신규 위반", "failed": "테스트 실패",
         "skipped": "건너뛴 테스트", "statement": "구문 커버리지", "branch": "분기 커버리지", "mcdc": "MC/DC 커버리지"}


class BadReport(Exception):
    pass


def parse_time(s):
    t = dt.datetime.fromisoformat(s.replace("Z", "+00:00"))
    return t if t.tzinfo else t.replace(tzinfo=dt.timezone.utc)


def read_sarif(path):
    out = {k: 0 for k in COLS[:6]}
    findings, times = [], []
    doc = json.load(open(path, encoding="utf-8"))
    for run in doc["runs"]:
        for inv in run.get("invocations", []):
            if inv.get("executionSuccessful") is False:
                raise BadReport("정적분석 실행이 실패한 리포트입니다")
            if inv.get("endTimeUtc"):
                times.append(parse_time(inv["endTimeUtc"]))
        for r in run.get("results", []):
            if r.get("baselineState") == "absent":
                continue  # 이미 해결된 위반
            level = r.get("level", "warning")
            if level == "none":
                continue
            if level not in LEVEL:
                raise BadReport(f"알 수 없는 level: {level}")
            status = [s.get("status", "accepted") for s in r.get("suppressions", [])]
            if status and all(s == "accepted" for s in status):
                out["deviations"] += 1
                continue
            pending = "underReview" in status
            out["deviations_pending"] += pending
            out[LEVEL[level]] += 1
            # 권고(Advisory) 수준의 신규 위반은 게이트 대상이 아니다
            new = r.get("baselineState") == "new" and level != "note"
            out["new"] += new
            loc = (r.get("locations") or [{}])[0].get("physicalLocation", {})
            findings.append({"rule": r.get("ruleId", ""), "level": LEVEL[level], "text": r["message"].get("text", ""),
                             "file": loc.get("artifactLocation", {}).get("uri", ""),
                             "line": loc.get("region", {}).get("startLine"), "new": new, "pending": pending})
    if not times:
        raise BadReport("invocations.endTimeUtc가 없어 실행 시각을 알 수 없습니다")
    return out, findings, max(times)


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


def pct(row, metric):
    found, hit = COVER[metric]
    return row[hit] / row[found] * 100 if row[found] else None


def check(row, gate):
    """게이트를 통과하지 못한 항목 목록. 비어 있으면 통과."""
    fails = []
    for k in ("mandatory", "required", "new", "failed", "skipped"):
        if gate[k] is not None and row[k] > gate[k]:
            fails.append({"k": k, "label": LABEL[k], "value": row[k], "limit": gate[k]})
    for k in COVER:
        if gate[k] is None:
            continue
        v = pct(row, k)
        if v is None or v < gate[k]:
            # 88.96%가 89.0%로 반올림돼 기준을 넘은 것처럼 보이지 않도록 버림한다
            fails.append({"k": k, "label": LABEL[k], "value": None if v is None else int(v * 10) / 10, "limit": gate[k]})
    return fails


def read_history(path):
    hist = {}
    if os.path.exists(path):
        for r in csv.DictReader(open(path, encoding="utf-8")):
            hist[(r["date"], r["module"])] = {k: float(r[k]) if k == "time_s" else int(r[k]) for k in COLS}
    return hist


def trend_of(hist, catalog, gates, first, days):
    """날짜별 합계. 그날 결과가 없는 모듈은 직전 값을 이어 써서 누락이 개선처럼 보이지 않게 한다."""
    trend, current = [], {}
    for (day, p), row in sorted(hist.items()):
        if day < first.isoformat() and p in catalog:
            current[p] = row
    for i in range(days):
        day = (first + dt.timedelta(days=i)).isoformat()
        ran = [p for p in catalog if (day, p) in hist]
        current.update({p: hist[(day, p)] for p in ran})
        if current:
            t = {k: round(sum(r[k] for r in current.values()), 1) for k in COLS}
            t.update(date=day, ran=len(ran), gate_pass=sum(not check(hist[(day, p)], gates[catalog[p]["asil"]]) for p in ran))
            trend.append(t)
    return trend


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default="quality")
    ap.add_argument("--catalog", default="site/data/catalog.json")
    ap.add_argument("--project", default="issue/project.json")
    ap.add_argument("--out", default="site/data/quality.json")
    ap.add_argument("--days", type=int, default=28)
    ap.add_argument("--record", action="store_true", help="최신 결과를 history.csv에 기록")
    a = ap.parse_args()

    project = json.load(open(a.project, encoding="utf-8"))
    tz = dt.timezone(dt.timedelta(hours=project.get("timezone_offset_hours", 9)))
    as_of = dt.date.fromisoformat(project["as_of"]) if project.get("as_of") else dt.datetime.now(tz).date()
    last_night = as_of - dt.timedelta(days=1)
    gates = json.load(open(os.path.join(a.root, "gates.json"), encoding="utf-8"))["by_asil"]
    catalog = {m["p"]: m for m in json.load(open(a.catalog, encoding="utf-8"))["modules"]}
    hist_path = os.path.join(a.root, "history.csv")
    hist = read_history(hist_path)
    reports = os.path.join(a.root, "reports")

    errors = [f"gates.json에 ASIL {m['asil']} 기준이 없습니다 ({p})" for p, m in catalog.items() if m["asil"] not in gates]
    for d, _, files in os.walk(reports):
        mod = "//" + os.path.relpath(d, reports).replace(os.sep, "/")
        if any(f in REPORTS for f in files) and mod not in catalog:
            errors.append(f"{d}: SW 카탈로그에 없는 모듈입니다")

    modules = []
    for p, m in catalog.items():
        d = os.path.join(reports, p[2:])
        entry = {"p": p, "measured": None, "status": "none", "fails": [], "missing": []}
        entry["missing"] = [f for f in REPORTS if not os.path.exists(os.path.join(d, f))]
        modules.append(entry)
        if entry["missing"] or m["asil"] not in gates:
            continue
        try:
            step = REPORTS[0]
            sa, findings, t1 = read_sarif(os.path.join(d, step))
            step = REPORTS[1]
            ut, failures, t2 = read_junit(os.path.join(d, step))
            step = REPORTS[2]
            cov, cov_files = read_lcov(os.path.join(d, step))
        except (BadReport, ValueError, KeyError, ET.ParseError) as e:
            errors.append(f"{os.path.join(d, step)}: {e if isinstance(e, BadReport) else f'형식 오류 ({e!r})'}")
            continue
        row = {**sa, **ut, **cov}
        # 셋 중 가장 오래된 리포트를 기준으로 삼아야 일부만 갱신된 모듈을 놓치지 않는다
        day = min(t1, t2).astimezone(tz).date()
        hist[(day.isoformat(), p)] = row
        streak, n = day, 0
        while hist.get((streak.isoformat(), p), {}).get("failed"):
            n, streak = n + 1, streak - dt.timedelta(days=1)
        entry.update(row, measured=day.isoformat(), stale=max(0, (last_night - day).days), fail_days=n,
                     fails=check(row, gates[m["asil"]]), findings=findings, failures=failures, files=cov_files)
        entry["status"] = "stale" if entry["stale"] else "fail" if entry["fails"] else "pass"

    if errors:
        sys.exit("품질 리포트 오류:\n" + "\n".join("  " + e for e in errors))

    first = last_night - dt.timedelta(days=a.days - 1)
    # 제품 라인업별 추이. 라인업을 지정하지 않은 모듈은 모든 라인업에 넣는다
    trends = {l["id"]: trend_of(hist, {p: m for p, m in catalog.items() if not m.get("lu") or l["id"] in m["lu"]}, gates, first, a.days)
              for l in project.get("lineups", [])}

    if a.record:
        with open(hist_path, "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(["date", "module", *COLS])
            w.writerows([*k, *(r[c] for c in COLS)] for k, r in sorted(hist.items()))

    data = {"generated": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
            "last_night": last_night.isoformat(), "gates": gates, "modules": modules,
            "trend": trend_of(hist, catalog, gates, first, a.days), "trends": trends}
    os.makedirs(os.path.dirname(a.out) or ".", exist_ok=True)
    json.dump(data, open(a.out, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    n = {s: sum(m["status"] == s for m in modules) for s in ("pass", "fail", "stale", "none")}
    print(f"quality: 모듈 {len(modules)}개, 통과 {n['pass']}, 미달 {n['fail']}, 오래됨 {n['stale']}, 없음 {n['none']} -> {a.out}",
          file=sys.stderr)


if __name__ == "__main__":
    main()
