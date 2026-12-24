# issue

Jira를 대신하는 티켓 폴더입니다. Markdown 파일 하나가 티켓 하나입니다.

```
배포 task (deployment/)
 ├─ contains → Smoketest epic (smoketest/)   배포 task마다 반드시 1개
 │              └─ 통합검증 task (integration/)  nightly 1회 = 1개
 └─ contains → CR epic (cr/)
                └─ SW 개발 task (sw-dev/)
```

위에서 아래로는 배포 task의 `contains`가, 아래에서 위로는 SW 개발 task와 통합검증 task의 `parent`가 연결을 정합니다.

## 티켓 형식

파일 맨 위 `---` 사이의 필드만 대시보드에 반영됩니다. 그 아래 본문은 사람이 읽는 설명입니다. 파일 이름은 `key`와 같아야 합니다.

| type | 필수 필드 | 선택 필드 |
|---|---|---|
| 배포 task | summary, status, due | contains, resolved(완료일), start(없으면 created), lineup, domain, velocity(주간 완료 포인트) |
| CR epic | summary, status, status_since, updated, team | lineup(배포 task에 연결되지 않았을 때만), asil, module, ci(pass/fail), blocked(차단 사유), resolved |
| SW 개발 task | summary, status, parent, points | team, module, resolved |
| Smoketest epic | summary, status | |
| 통합검증 task | summary, status, parent, date, result(pass/fail), passed, total | included(반영된 CR epic), cl, duration_h, cause |

- CR epic의 status: `Backlog`, `분석`, `개발`, `리뷰`, `검증`, `완료`
- 나머지 티켓의 status: `할 일`, `진행 중`, `완료`
- 날짜는 `YYYY-MM-DD`, 목록은 `[CR-1021, CR-1034]` 형식입니다.

## 제품 라인업

- 라인업 목록과 화면에 나오는 이름은 `project.json`의 `lineups`에 있습니다. 이름을 바꾸려면 `name`만 고칩니다.
- 배포 task의 `lineup`에 id를 적습니다. 두 라인업이 함께 쓰면 `[lineup-a, lineup-b]`로 적습니다.
- CR epic과 하위 티켓은 배포 task의 라인업을 따릅니다. 모듈의 라인업은 `OWNERS` 파일의 `# LINEUP:`에 적습니다.
- 라인업이 없는 배포 task는 모든 라인업에 나타나고, 모르는 id는 오류로 표시됩니다.

## 자주 하는 일

- **작업 완료**: SW 개발 task의 `status`를 `완료`로 바꿉니다. 진행률이 다시 계산됩니다.
- **CR 단계 이동**: CR epic의 `status`와 함께 `status_since`, `updated`를 그날 날짜로 바꿉니다.
- **배포에 CR 추가**: 배포 task의 `contains`에 CR 키를 넣습니다.
- **배포 완료**: 배포 task의 `status`를 `완료`로 바꾸고 `resolved`에 완료일을 적습니다. 배포 이력 메뉴로 옮겨집니다. 어느 제품의 배포인지는 `schedule/schedule.json`의 `targets`에서 읽습니다.
- **nightly 결과 추가**: `integration/`에 티켓을 새로 만들고 `parent`에 smoketest epic 키를 넣습니다.

`main`에 반영하면 열려 있는 대시보드가 3분 안에 새 내용을 읽습니다. 새로고침 버튼을 누르면 바로 확인합니다. 없는 티켓을 가리키거나 필수 필드가 빠진 티켓은 빼고 계산하며, 화면과 GitHub Actions에 오류가 표시됩니다.

`project.json`의 `as_of`는 샘플의 기준일입니다. 지우면 오늘 날짜로 계산합니다.
