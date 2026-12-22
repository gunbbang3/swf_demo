# quality

SW 품질 탭이 읽는 데이터입니다. 지금 들어 있는 리포트와 이력은 샘플입니다.

| 경로 | 내용 |
|---|---|
| `gates.json` | ASIL별 품질 게이트 기준. 팀에서 합의한 값으로 고칩니다 |
| `reports/<모듈>/static-analysis.sarif` | 정적분석 결과 (SARIF 2.1.0) |
| `reports/<모듈>/test.xml` | 단위테스트 결과 (JUnit XML. `bazel test`의 test.xml) |
| `reports/<모듈>/coverage.dat` | 커버리지 (LCOV. `bazel coverage`의 coverage.dat) |
| `history.csv` | 밤마다 모듈별 한 줄씩 쌓는 이력. 28일 추이에 씁니다 |

`<모듈>`은 `monorepo/` 아래 경로와 같습니다. 예: `reports/adas/radar_fusion/`

## 읽는 규칙

- **위반 등급**: SARIF `level`의 error는 Mandatory, warning은 Required, note는 Advisory로 셉니다.
- **신규 위반**: `baselineState`가 `new`인 Mandatory와 Required 위반입니다.
- **deviation**: `suppressions`의 `status`가 `accepted`면 위반에서 빼고, `underReview`면 승인될 때까지 위반으로 셉니다.
- **커버리지**: `LF/LH`는 구문, `BRF/BRH`는 분기, `MCF/MCH`는 MC/DC입니다. MC/DC 기록은 LCOV 2.x 형식입니다.
- **게이트 상태**: 어젯밤 리포트가 없으면 이전 결과가 좋아도 통과로 보지 않습니다. 파일 3개 중 가장 오래된 시각을 기준으로 합니다.

리포트가 깨졌거나 SW 카탈로그에 없는 모듈이면 수집이 오류로 멈추고 사이트를 배포하지 않습니다.

## nightly 연결

Buildkite nightly가 모듈별 리포트 3개를 이 폴더에 넣은 뒤 아래를 실행하고 `history.csv`를 submit합니다.

```
python3 scripts/collect_owners.py
python3 scripts/collect_quality.py --record
```

기준일은 `issue/project.json`의 `as_of`를 따릅니다. 실제 리포트를 연결할 때는 `as_of`를 지웁니다.
