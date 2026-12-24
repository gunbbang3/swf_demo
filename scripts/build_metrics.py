#!/usr/bin/env python3
"""metrics/의 정의와 이벤트로 DORA와 KR을 계산해 site/data/metrics.json을 만든다.

  python3 scripts/build_metrics.py

정의(dora.yaml, okr.yaml)를 바꾸면 지난 주의 값까지 모두 다시 계산된다. 형식은 metrics/README.md에 있다.
"""
import argparse, datetime as dt, glob, json, math, sys

import yaml

KST = dt.timezone(dt.timedelta(hours=9))
UNITS = {"hours": 3600, "days": 86400}
NEED = {  # 계산식마다 필요한 값
    "per_week": {"of"}, "lead_time": {"percentile", "unit"}, "failure_rate": set(), "check": set(),
    "elapsed": {"from", "to", "key", "percentile", "unit"}, "percentile": {"event", "value", "percentile"},
    "ratio": {"event", "ok"}, "share": {"event", "part", "total"},
}
EVENTS = {  # 이벤트 종류마다 필요한 값
    "submit": {"cl"}, "release": {"release", "state", "cl"}, "build": {"pipeline", "result"}, "integrated": {"cl"},
    "incident_opened": {"incident", "release"}, "incident_resolved": {"incident", "action"},
    "rebuild": {"identical", "targets"}, "trace_scan": {"blocked", "missing"}, "test_inventory": {"bazel", "tests"},
}


def percentile(values, p):
    """가까운 두 값 사이를 비례로 나눈 백분위수. PostgreSQL의 percentile_cont와 같다."""
    if not values:
        return None
    v, at = sorted(values), (len(values) - 1) * p / 100
    lo = math.floor(at)
    return v[lo] + (v[min(lo + 1, len(v) - 1)] - v[lo]) * (at - lo)


def match(event, where):
    return all(event.get(k) == v for k, v in (where or {}).items())


def load_events(folder, lineups, errors):
    events, seen = [], {}
    for path in sorted(glob.glob(f"{folder}/*.jsonl")):
        for n, line in enumerate(open(path, encoding="utf-8"), 1):
            if not line.strip():
                continue
            where = f"{path}:{n}"
            try:
                e = json.loads(line)
                e["t"] = dt.datetime.fromisoformat(e["at"])
                if e["t"].tzinfo is None:
                    raise ValueError(f"at에 시간대가 없습니다: {e['at']}")
            except (ValueError, KeyError, TypeError) as x:
                errors.append(f"{where}: 읽을 수 없는 이벤트입니다: {x}")
                continue
            if e.get("type") not in EVENTS:
                errors.append(f"{where}: 알 수 없는 type입니다: {e.get('type')}")
            elif missing := sorted({"id", *EVENTS[e["type"]]} - e.keys()):
                errors.append(f"{where}: {', '.join(missing)}가 없습니다")
            elif e.get("lineup") is not None and e["lineup"] not in lineups:
                errors.append(f"{where}: 모르는 lineup입니다: {e['lineup']}")
            elif e["id"] in seen:
                errors.append(f"{where}: id {e['id']}가 {seen[e['id']]}에도 있습니다")
            else:
                seen[e["id"]] = where
                events.append(e)
    known = {(k, e[k]) for e in events for t, k in (("release", "release"), ("incident_opened", "incident")) if e["type"] == t}
    for e in events:   # 이어지지 않는 이벤트를 조용히 빼면 실패율과 복구 시간이 좋아 보인다
        k = {"incident_opened": "release", "incident_resolved": "incident"}.get(e["type"])
        if k and (k, e[k]) not in known:
            errors.append(f"{seen[e['id']]}: {k} {e[k]}의 기록이 없습니다")
    return sorted(events, key=lambda e: e["t"])


class Calculator:
    """한 라인업(또는 전체)의 이벤트로 어느 시점까지의 지표 값을 계산한다. 값은 (값, 표본 수)로 돌려준다."""

    def __init__(self, events, deployment, checks=()):
        self.events, self.checks = events, checks
        self.deploys = [e for e in events if e["type"] == deployment["event"] and match(e, deployment.get("where"))]
        # 배포마다 앞 배포 다음의 submit이 새로 포함된다. CL 번호는 라인업 안에서 늘어나기만 한다
        self.shipped, last = [], {}
        submits = [e for e in events if e["type"] == "submit"]
        for d in self.deploys:
            prev = last.get(d.get("lineup"), 0)
            self.shipped += [(s, d) for s in submits if s.get("lineup") == d.get("lineup") and prev < s["cl"] <= d["cl"]]
            last[d.get("lineup")] = max(prev, d["cl"])

    def value(self, calc, end, window, kr=None):
        start, kind = end - dt.timedelta(days=window), calc["kind"]
        inside = lambda e: start < e["t"] <= end
        pick = lambda type_, where=None: [e for e in self.events if e["type"] == type_ and inside(e) and match(e, where)]
        deploys = [d for d in self.deploys if inside(d)]
        rate = lambda part, total: (part / total * 100 if total else None, total)
        if kind == "per_week":
            return len(deploys) / (window / 7), len(deploys)
        if kind == "lead_time":
            took = [(d["t"] - s["t"]).total_seconds() / UNITS[calc["unit"]] for s, d in self.shipped if inside(d)]
            return percentile(took, calc["percentile"]), len(took)
        if kind == "failure_rate":
            failed = {e["release"] for e in self.events if e["type"] == "incident_opened" and e["t"] <= end}
            return rate(sum(d["release"] in failed for d in deploys), len(deploys))
        if kind == "elapsed":
            key, known = calc["key"], {d["release"] for d in self.deploys}
            begin = {e[key]: e for e in self.events if e["type"] == calc["from"] and match(e, calc.get("where"))
                     and (calc.get("of") != "deployment" or e["release"] in known)}
            took = [(e["t"] - begin[e[key]]["t"]).total_seconds() / UNITS[calc["unit"]] for e in pick(calc["to"]) if e[key] in begin]
            return percentile(took, calc["percentile"]), len(took)
        if kind == "percentile":
            values = [e[calc["value"]] for e in pick(calc["event"], calc.get("where"))]
            return percentile(values, calc["percentile"]), len(values)
        if kind == "ratio":
            all_ = pick(calc["event"], calc.get("where"))
            return rate(sum(match(e, calc["ok"]) for e in all_), len(all_))
        if kind == "share":
            all_ = pick(calc["event"], calc.get("where"))
            return rate(sum(e[calc["part"]] for e in all_), sum(e[calc["total"]] for e in all_))
        if kind == "check":
            done = [c for c in self.checks if c["kr"] == kr and c["date"] <= end.date()]
            return (done[-1]["value"], len(done)) if done else (None, 0)


def check_calc(name, calc, errors):
    kind = (calc or {}).get("kind")
    if kind not in NEED:
        return errors.append(f"{name}: 알 수 없는 계산식입니다: {kind}")
    if missing := sorted(NEED[kind] - calc.keys()):
        errors.append(f"{name}: calc에 {', '.join(missing)}가 없습니다")
    for k in ("event", "from", "to"):
        if k in calc and calc[k] not in EVENTS:
            errors.append(f"{name}: 알 수 없는 이벤트입니다: {calc[k]}")
    if "unit" in calc and calc["unit"] not in UNITS:
        errors.append(f"{name}: unit은 hours나 days여야 합니다: {calc['unit']}")
    if calc.get("of", "deployment") != "deployment":
        errors.append(f"{name}: of에는 deployment만 쓸 수 있습니다: {calc['of']}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default="metrics")
    ap.add_argument("--project", default="issue/project.json")
    ap.add_argument("--out", default="site/data/metrics.json")
    a = ap.parse_args()
    errors = []
    read = lambda name: yaml.safe_load(open(f"{a.root}/{name}", encoding="utf-8"))
    try:
        dora, okr, checks = read("dora.yaml"), read("okr.yaml"), read("checks.yaml") or []
    except yaml.YAMLError as x:
        sys.exit(f"지표 정의 오류:\n  {x}")
    project = json.load(open(a.project, encoding="utf-8"))
    lineups = [l["id"] for l in project["lineups"]]
    as_of = dt.date.fromisoformat(project["as_of"]) if project.get("as_of") else dt.datetime.now(KST).date()
    now = dt.datetime.combine(as_of, dt.time.max, KST)

    ids = {k["id"] for k in okr["krs"]}
    for name, m in dora["metrics"].items():
        check_calc(f"dora.yaml {name}", m.get("calc"), errors)
    if dora["deployment"]["event"] != "release":
        errors.append("dora.yaml: deployment.event는 release여야 합니다")
    for k in okr["krs"]:
        check_calc(f"okr.yaml {k['id']}", k.get("calc"), errors)
        if set(k["target"]) not in ({"ge"}, {"le"}):
            errors.append(f"okr.yaml {k['id']}: target은 ge나 le 하나여야 합니다")
        if k["id"].split()[0] not in {o["id"] for o in okr["objectives"]}:
            errors.append(f"okr.yaml {k['id']}: Objective가 없습니다")
    for c in checks:
        if c.get("kr") not in ids or not isinstance(c.get("date"), dt.date) or not isinstance(c.get("value"), (int, float)) or not c.get("evidence"):
            errors.append(f"checks.yaml: kr, date, value, evidence를 확인하세요: {c}")
    if errors:   # 정의가 틀리면 이벤트를 읽어도 계산할 수 없다
        sys.exit("지표 정의 오류:\n  " + "\n  ".join(errors))
    checks.sort(key=lambda c: c["date"])
    events = load_events(f"{a.root}/events", lineups, errors)
    events = [e for e in events if e["t"] <= now]

    def series(calc, spec, name, m, kr=None):
        points = [now - dt.timedelta(weeks=i) for i in reversed(range(spec["weeks"]))]
        try:
            got = [calc.value(m["calc"], p, spec["window_days"], kr) for p in points]
        except (KeyError, TypeError) as x:
            errors.append(f"{name}: 이벤트에 계산할 값이 없습니다: {x}")
            return {"s": [], "n": 0}
        return {"s": [None if v is None else round(v, 2) for v, _ in got], "n": got[-1][1]}

    out = {"dora": {}, "krs": []}
    for l in lineups:
        calc = Calculator([e for e in events if e.get("lineup") == l], dora["deployment"])
        out["dora"][l] = {k: {**{f: m[f] for f in ("label", "unit", "better", "def", "kr", "owner")}, **series(calc, dora, f"dora.yaml {k}", m)}
                          for k, m in dora["metrics"].items()}
    calc = Calculator(events, dora["deployment"], checks)
    for k in okr["krs"]:
        (sign, target), (o, kr) = next(iter(k["target"].items())), k["id"].split()
        s = series(calc, okr, f"okr.yaml {k['id']}", k, k["id"])
        last = next((c for c in reversed(checks) if c["kr"] == k["id"] and c["date"] <= as_of), None) if k["calc"]["kind"] == "check" else None
        out["krs"].append({"o": o, "k": kr, "t": k["title"], "unit": k["unit"], "dir": sign, "target": target, "base": k["baseline"], "owner": k["owner"],
                           "src": k["source"], "cur": s["s"][-1] if s["s"] else None, **s, "manual": k["calc"]["kind"] == "check",
                           "check": last and {"date": last["date"].isoformat(), "evidence": last["evidence"]}})
    if errors:
        sys.exit("지표 데이터 오류:\n  " + "\n  ".join(errors))
    out = {"generated": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), "asOf": as_of.isoformat(), "events": len(events),
           "deployment": dora["deployment"]["name"], "weeks": dora["weeks"], "windowDays": dora["window_days"], "okrVersion": okr["version"],
           "dora": out["dora"], "objectives": [{"k": o["id"], "t": o["title"], "ph": o["phase"]} for o in okr["objectives"]], "krs": out["krs"]}
    with open(a.out, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, separators=(",", ":"))
    empty = [f"{l} {k}" for l, ms in out["dora"].items() for k, m in ms.items() if m["s"][-1] is None] + [f"{k['o']} {k['k']}" for k in out["krs"] if k["cur"] is None]
    for name in empty:
        print(f"최근 값 없음: {name}", file=sys.stderr)
    print(f"metrics: 이벤트 {len(events)}개, DORA {len(dora['metrics'])}개 x 라인업 {len(lineups)}개, KR {len(out['krs'])}개 -> {a.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
