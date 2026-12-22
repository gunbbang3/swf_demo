# schedule

프로젝트 진행 화면의 간트 차트가 읽는 일정입니다. 티켓과 따로 관리합니다. 지금 들어 있는 일정은 샘플입니다.

`schedule.json`은 제품 라인업 id(`issue/project.json`의 `lineups`)마다 두 목록을 가집니다.

**stages**: 제품 개발 단계 (A-Sample, B-Sample, C-Sample, Pre-Production, Production). 날짜 순서대로 적습니다

| 필드 | 내용 |
|---|---|
| id | SW 배포가 가리킬 이름. 라인업 안에서 겹치지 않아야 합니다 |
| name | 화면에 나올 이름 |
| start | 단계 시작일(`YYYY-MM-DD`). 다음 단계가 시작할 때까지 이어집니다 |

**sw_releases**: 단계가 시작하기 전에 나가야 하는 SW 배포. 둘 중 한 가지로 적습니다.

- 배포 task가 있을 때: `{"task": "DEP-415", "stage": "b"}`. 이름, 기간, 진행률, 예상 완료일은 티켓에서 가져옵니다. 시작일은 티켓의 `start`이고, 없으면 `created`입니다.
- 아직 티켓이 없을 때: `{"name": "C-Sample SW 1.0", "stage": "c", "start": "2027-03-01", "end": "2027-06-11"}`. 끝난 배포는 `"done": true`를 붙입니다.

`stage`는 생략할 수 있습니다. 목록에 없는 진행 중 배포 task도 단계 연결 없이 차트에 나옵니다.

`main`에 반영하면 열려 있는 화면이 3분 안에 읽습니다. 날짜가 잘못됐거나 없는 티켓·단계를 가리키면 그 항목만 빼고 오류를 표시합니다.
