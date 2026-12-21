#!/usr/bin/env python3
"""seed/sample.json 내용을 Jira Cloud 프로젝트에 샘플 이슈로 만든다.

  JIRA_BASE_URL=... JIRA_EMAIL=... JIRA_API_TOKEN=... python3 scripts/seed_jira.py --project SWF

만드는 것:
  - "Contains" 이슈 링크 유형 (없으면, Jira 관리자 권한 필요)
  - 배포 task (Task + label deployment-task) 5개
  - 배포 task마다 smoketest epic 1개 (없는 배포 1건은 규칙 위반 예시로 일부러 뺌)와 nightly 통합검증 task
  - CR epic (Epic + label cr)과 SW 개발 task (Task + label sw-dev, parent = epic)
모든 이슈에 label swf-seed가 붙는다. 이미 swf-seed 이슈가 있으면 --force 없이는 멈춘다.
"""
import argparse, datetime as dt, json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from collect_jira import Jira  # noqa: E402

STAGES = ["backlog", "analysis", "dev", "review", "verify", "done"]


def adf(lines):
    return {"type": "doc", "version": 1, "content": [
        {"type": "paragraph", "content": [{"type": "text", "text": l}]} for l in lines if l]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--project", default="SWF")
    ap.add_argument("--force", action="store_true")
    a = ap.parse_args()
    J = Jira(os.environ["JIRA_BASE_URL"], os.environ["JIRA_EMAIL"], os.environ["JIRA_API_TOKEN"])
    S = json.load(open("seed/sample.json", encoding="utf-8"))
    C = json.load(open("config/jira.json", encoding="utf-8"))
    today = dt.datetime.now(dt.timezone(dt.timedelta(hours=C.get("timezone_offset_hours", 0)))).date()

    if J.search(f"project = {a.project} AND labels = swf-seed", ["summary"]) and not a.force:
        sys.exit("이미 swf-seed 이슈가 있습니다. 다시 만들려면 --force")

    types = J.call("GET", "/rest/api/3/issueLinkType")["issueLinkTypes"]
    link = next((t["name"] for t in types if t["outward"].lower() == "contains"), None)
    if not link:
        J.call("POST", "/rest/api/3/issueLinkType", {"name": "Contains", "inward": "is contained in", "outward": "contains"})
        link = "Contains"

    def create(itype, summary, labels, parent=None, due=None, desc=None):
        f = {"project": {"key": a.project}, "issuetype": {"name": itype}, "summary": summary,
             "labels": labels + ["swf-seed"]}
        if parent:
            f["parent"] = {"key": parent}
        if due:
            f["duedate"] = due
        if desc:
            f["description"] = adf(desc)
        k = J.call("POST", "/rest/api/3/issue", {"fields": f})["key"]
        print(itype, k, summary, file=sys.stderr)
        return k

    def move(key, cat):  # cat: new / indeterminate / done
        if cat == "new":
            return
        for t in J.call("GET", f"/rest/api/3/issue/{key}/transitions")["transitions"]:
            if t["to"]["statusCategory"]["key"] == cat:
                J.call("POST", f"/rest/api/3/issue/{key}/transitions", {"transition": {"id": t["id"]}})
                return

    def contains(outer, inner):
        J.call("POST", "/rest/api/3/issueLink", {"type": {"name": link},
                                                 "outwardIssue": {"key": inner}, "inwardIssue": {"key": outer}})

    rel_key = {}
    last = today - dt.timedelta(days=1)
    for r in S["releases"]:
        rk = create("Task", r["name"], ["deployment-task", f"domain:{r['domain']}", f"vel:{r['vel']}"], due=r["target"])
        rel_key[r["key"]] = rk
        sm = r.get("smoke")
        if not sm:
            continue  # 규칙 위반 예시: smoketest epic 없는 배포 task
        sk = create("Epic", f"[Smoke] {r['name']} incremental smoketest", ["smoketest"])
        contains(rk, sk)
        pat, causes, fi = sm["pat"], list(sm.get("causes", [])), 0
        n = len(pat)
        for i, c in enumerate(pat):
            if c == "-":
                continue  # 누락된 밤 예시
            d = last - dt.timedelta(days=n - 1 - i)
            fail = c == "F"
            cause = causes[fi] if fail and fi < len(causes) else ""
            fi += fail
            tk = create("Task", f"Nightly incremental smoketest {d.isoformat()}", ["integration-verification"], parent=sk, desc=[
                f"date: {d.isoformat()}", f"result: {'fail' if fail else 'pass'}",
                f"passed: {sm['total'] - (2 + i % 3) if fail else sm['total']}", f"total: {sm['total']}",
                f"crs: {1 + i // 3}", f"cl: {48000 + int(r['key'].split('-')[1]) * 7 + i * 41}",
                f"duration_h: {3.1 + (i % 3) * 0.3:.1f}", f"cause: {cause}" if cause else ""])
            move(tk, "done")

    STT = ["요구사항 분석 (SWE.1)", "아키텍처·인터페이스 설계 (SWE.2)", "상세 설계 및 구현 (SWE.3)",
           "단위 검증 (SWE.4)", "통합 테스트 (SWE.5)", "적격성 검증·추적성 갱신 (SWE.6)"]
    modcr = S["catalog"]["modcr"]
    for e in S["epics"]:
        labels = ["cr", f"team:{e['team']}", f"asil:{e['asil']}", f"stage:{STAGES[e['st']]}", f"ci:{e['ci']}",
                  f"stage-since:{(today - dt.timedelta(days=e['age'])).isoformat()}"]
        if e.get("blk"):
            labels.append("blocked")
        if e["key"] in modcr:
            labels.append("mod:" + modcr[e["key"]][2:])
        ek = create("Epic", e["title"], labels, desc=[f"차단 사유: {e['blk']}" if e.get("blk") else ""])
        if e.get("rel"):
            contains(rel_key[e["rel"]], ek)
        # SW 개발 task: 대시보드 샘플과 같은 규칙으로 포인트를 나눔
        n = max(2, min(6, round(e["total"] / 5)))
        base, rest, left = e["total"] // n, e["total"] % n, e["done"]
        for i in range(n):
            pt = base + (1 if i < rest else 0)
            if left >= pt:
                st, left = "done", left - pt
            elif left > 0 or (i == 0 and e["st"] >= 2):
                st, left = "indeterminate", 0
            else:
                st = "new"
            tk = create("Task", STT[round(i * 5 / max(n - 1, 1))] + f" · {e['title']}", ["sw-dev", f"pt:{pt}"], parent=ek)
            move(tk, st)
        if e["st"] == 5:
            move(ek, "done")
        elif e["st"] >= 2:
            move(ek, "indeterminate")
    print("완료", file=sys.stderr)


if __name__ == "__main__":
    main()
