# schedule

프로젝트 진행 화면의 간트 차트가 읽는 일정입니다. 티켓과 따로 관리합니다. 지금 들어 있는 제품 이름(태양계 행성)과 날짜는 샘플입니다.

`schedule.json`은 이렇게 나뉩니다.

- **stages**: 모든 제품이 함께 쓰는 개발 단계의 순서와 이름 (A-Sample, B-Sample, C-Sample, Pre-Production, Production)
- **제품 라인업 id** (`issue/project.json`의 `lineups`): 그 라인업의 `products`와 `sw_releases`

## products

```
{"id": "venus", "name": "금성", "stages": {"a": "2026-09-18", "b": "2027-02-26", ...}}
```

- `name`이 차트에 나옵니다. `id`는 SW 배포가 가리키는 값이므로 라인업 안에서 겹치지 않아야 합니다.
- `stages`에는 단계 id마다 시작일(`YYYY-MM-DD`)을 적습니다. 다음 단계가 시작할 때까지 이어집니다. 아직 정해지지 않은 단계는 뺄 수 있습니다.

## sw_releases

단계가 시작하기 전에 나가야 하는 SW 배포입니다. 둘 중 한 가지로 적습니다.

- 배포 task가 있을 때: `{"task": "DEP-415", "targets": [...]}`. 이름, 기간, 진행률, 예상 완료일은 티켓에서 가져옵니다. 시작일은 티켓의 `start`이고, 없으면 `created`입니다.
- 아직 티켓이 없을 때: `{"name": "통합 SW 2.0", "start": "2027-03-01", "end": "2027-06-04", "targets": [...]}`. 끝난 배포는 `"done": true`를 붙입니다.

`targets`는 이 SW를 쓰는 제품과 단계입니다. 예: `[{"product": "mercury", "stage": "c"}, {"product": "venus", "stage": "b"}]`. 여러 개면 가장 먼저 시작하는 단계를 기준으로 여유를 계산합니다. 생략할 수 있습니다.

목록에 없는 진행 중 배포 task도 단계 연결 없이 차트에 나옵니다.

`main`에 반영하면 열려 있는 화면이 3분 안에 읽습니다. 날짜가 잘못됐거나 없는 티켓·제품·단계를 가리키면 그 항목만 빼고 오류를 표시합니다.
