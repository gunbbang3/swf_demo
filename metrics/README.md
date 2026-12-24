# DORA·OKR 지표

지표를 정의, 이벤트, 계산 결과로 나눠 관리합니다. 실제 모노레포에서는 이 폴더가 `//main/metrics`에 해당합니다.

| 파일 | 내용 | 실제 환경에서 두는 곳 |
|---|---|---|
| `dora.yaml` | 배포 기준, 지표 4개의 계산식과 담당자 | Perforce `//main/metrics` (변경은 CL 리뷰) |
| `okr.yaml` | Objective, KR의 목표, 베이스라인, 계산식, 담당자 | Perforce `//main/metrics` |
| `checks.yaml` | 자동으로 모으기 어려운 KR의 점검 값, 측정일, 근거 | Perforce `//main/metrics` |
| `events/YYYY-MM.jsonl` | 원본 이벤트. 한 줄이 한 건 | PostgreSQL 이벤트 테이블 |
| `site/data/metrics.json` | 계산 결과. 저장소에 올리지 않음 | PostgreSQL 집계 테이블 |

지금 이벤트와 점검 값은 모두 만든 샘플입니다. 이 저장소는 공개이므로 실제 데이터를 넣지 마세요.

## 원칙

- 값을 직접 적지 않고 이벤트에서 계산합니다. 계산식을 바꾸면 지난 주의 값까지 같은 식으로 다시 계산됩니다.
- 이벤트는 추가만 합니다. 잘못된 기록도 지우지 않고 바로잡는 이벤트를 새로 남깁니다.
- DORA는 상시 보는 건강 지표, OKR은 분기 목표입니다.
- 라인업과 팀의 흐름을 보는 용도이며 개인 평가에 쓰지 않습니다. 그래서 이벤트에 사람 이름을 넣지 않습니다.

## 배포 기준 바꾸기

`dora.yaml`의 `deployment`가 무엇을 배포로 셀지 정합니다. 지금은 승인된 릴리스입니다. 아래처럼 바꾸면 매일 밤 만드는 릴리스 후보를 기준으로 네 지표가 모두 다시 계산됩니다.

```yaml
deployment:
  name: 릴리스 후보
  event: release
  where: {state: candidate}
```

## 이벤트

모든 이벤트에 `id`, `type`, `at`(시간대 포함)이 있습니다. 라인업에 속하면 `lineup`을 적습니다. 변경은 CL 번호로 잇습니다.

| `type` | 추가 필드 | 원천 |
|---|---|---|
| `submit` | `cl`, `interface` | Perforce submit trigger |
| `build` | `pipeline`(`pre-submit`, `nightly`), `result`, `cl`, `minutes` 또는 `hours`, `misra`, `unit`, `covered`, `coverable` | Buildkite, Bazel BEP |
| `release` | `release`, `state`(`candidate`, `approved`), `cl`(포함한 마지막 CL), `sbom`, `manifest` | Buildkite 릴리스 파이프라인 |
| `incident_opened`, `incident_resolved` | `incident`, `release` / `action`(`back-out`, `hotfix`) | Jira |
| `integrated` | `cl` | 인터페이스 변경이 들어간 첫 통합 빌드 green |
| `rebuild` | `identical`, `targets` | 주간 재현성 잡 |
| `trace_scan` | `blocked`, `missing` | submit trigger 로그, trunk 스캔 |
| `test_inventory` | `bazel`, `tests` | bazel query |

PostgreSQL에서는 이런 테이블 하나로 받을 수 있습니다. 아직 실제 DB에 연결해 시험하지는 않았습니다.

```sql
CREATE TABLE metric_event (
  id      text PRIMARY KEY,          -- 같은 이벤트를 두 번 받아도 한 번만 남는다
  type    text        NOT NULL,
  at      timestamptz NOT NULL,
  lineup  text,
  cl      bigint,
  data    jsonb       NOT NULL DEFAULT '{}'
);
CREATE INDEX ON metric_event (type, at);
```

## 계산식

각 값은 기준일까지 `window_days`일을 모아 계산하고, 일주일씩 앞당겨 `weeks`개를 만듭니다. 모을 데이터가 없으면 0이 아니라 빈 값입니다.

| `kind` | 계산 |
|---|---|
| `per_week` | 주당 배포 횟수 |
| `lead_time` | submit부터 그 CL을 처음 포함한 배포까지의 시간. 같은 라인업의 CL만 셈 |
| `failure_rate` | 기간 안의 배포 중 장애가 연결된 비율. 최근 배포는 나중에 장애가 나면 값이 바뀜 |
| `elapsed` | `key`가 같은 `from`과 `to` 이벤트 사이의 시간. `to`가 일어난 날로 셈 |
| `percentile` | `value`의 백분위수 |
| `ratio` | 조건 `ok`를 모두 만족한 이벤트의 비율 |
| `share` | `part`의 합 ÷ `total`의 합 |
| `check` | `checks.yaml`에서 그날까지의 가장 최근 점검 값 |

## 실행

```
pip install -r metrics/requirements.txt
python3 scripts/build_metrics.py
```

모르는 계산식이나 이벤트, 겹친 id, 시간대 없는 시각이 있으면 위치를 알리고 실패하며, 배포도 멈춥니다. 확정된 지난 분기 값을 따로 고정해 보관하는 기능은 아직 없습니다.
