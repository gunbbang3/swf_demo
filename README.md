# SW Factory Dashboard

issue 폴더의 티켓, 코드베이스의 OWNERS 파일, 품질과 추적성 데이터를 읽어 프로젝트 진행 상황을 보여주는 대시보드입니다.
샘플 구현이며, 이 GitHub 저장소가 Perforce trunk 역할을 대신합니다.

## 구성

| 경로 | 내용 |
|---|---|
| `site/` | 대시보드 (정적 HTML). `site/data/*.json`을 읽어 그립니다 |
| `issue/` | Jira를 대신하는 Markdown 티켓. 형식은 [issue/README.md](issue/README.md) |
| `schedule/` | 제품 개발 단계와 SW 배포 계획. 간트 차트가 읽음. 형식은 [schedule/README.md](schedule/README.md) |
| `site/live.js`, `site/tickets.js`, `site/schedule.js`, `site/quality.js`, `site/trace.js` | 화면이 데이터를 읽고 계산하는 코드 |
| `scripts/build_tickets.mjs` | 배포 전 형식 검사, 첫 화면용 원문 묶음(`site/data/tickets.json`) 생성 |
| `server/` | Jira를 실시간 조회하는 서버. 사내에 둘 때 사용 |
| `scripts/collect_owners.py` | `monorepo/**/OWNERS` → `site/data/catalog.json` |
| `quality/` | 모듈별 정적분석·단위테스트·커버리지 Markdown(샘플)과 게이트 기준. 형식은 [quality/README.md](quality/README.md) |
| `monorepo/*/*/docs/`, `src/`, `test/` | sphinx-needs와 StrictDoc 요구사항 문서, 추적성 표식이 있는 샘플 소스. 형식은 [traceability/README.md](traceability/README.md) |
| `scripts/collect_trace.py` | sphinx-needs 빌드 결과 → `site/data/trace.json` |
| `site/sdoc.js` | StrictDoc이 만든 화면을 추적성 (StrictDoc) 메뉴 안에 표시 |
| `scripts/collect_sdoc.py` | StrictDoc 빌드 결과 → `site/data/sdoc.json` |
| `scripts/import_quality.py` | SARIF·JUnit·LCOV 리포트를 `quality/`의 Markdown으로 변환 |
| `monorepo/` | 샘플 모노레포. 디렉토리별 OWNERS 파일과 Bazel 패키지 |
| `metrics/` | DORA·OKR 정의, 샘플 이벤트, 분기 점검 기록 ([형식](metrics/README.md)) |
| `scripts/build_metrics.py` | `metrics/`의 정의와 이벤트로 지표를 계산 → `site/data/metrics.json` |
| `config/jira.json` | Jira 이슈 유형, 링크 이름, 라벨 규칙 |
| `.github/workflows/dashboard.yml` | `main` 변경 시와 매일 06:00 KST에 수집 후 GitHub Pages 배포 |

## 이슈 데이터가 반영되는 방식

이슈, 일정, 품질 데이터는 빌드할 때 굳히지 않고, 화면이 열려 있는 동안 원본에서 읽습니다. 어디서 읽을지는 `site/data/source.json`이 정합니다.

| 방식 | 원본 | 확인 주기 | 쓰는 곳 |
|---|---|---|---|
| `github` | 이 저장소 `main`의 `issue/`, `schedule/`, `quality/` 폴더 | 열 때, 3분마다, 새로고침 버튼 | GitHub Pages (지금) |
| `api` | `server/server.mjs`가 조회한 Jira | 열 때, 30초마다, 새로고침 버튼 | 사내 서버 |

- 화면은 먼저 배포 때 묶은 티켓으로 그린 뒤, 바뀐 티켓만 받아 다시 계산합니다.
- 조회에 실패하면 마지막 데이터를 보여주고 화면에 그 사실을 표시합니다. 로그인 없는 GitHub 조회는 IP마다 시간당 60회까지입니다.
- 일정과 품질 데이터는 Jira를 연결해도 저장소의 파일에서 읽습니다.
- 추적성은 sphinx-needs와 StrictDoc 빌드가 필요해 배포할 때 갱신됩니다. 열려 있는 화면은 새 빌드 결과를 3분마다 확인합니다.
- DORA·OKR은 배포할 때 `metrics/`의 이벤트로 다시 계산합니다. 열려 있는 화면은 새 결과를 3분마다 확인합니다.
- OWNERS는 배포할 때 갱신됩니다.

## 제품 라인업

상단 탭의 라인업 목록과 이름은 [issue/project.json](issue/project.json)의 `lineups`에서 정합니다. 배포 task는 `lineup` 필드, 모듈은 `OWNERS`의 `# LINEUP:`, DORA는 `metrics/events/` 이벤트의 `lineup`으로 구분합니다. Jira에서는 배포 task에 `lineup:<id>` 라벨을 붙입니다.

## 로컬 실행

```
node server/server.mjs      # http://127.0.0.1:8080, issue/ 폴더를 읽음
```

파일을 고치면 30초 안에 열린 화면에 반영됩니다. Node 20 이상이 필요하고 설치할 패키지는 없습니다.

추적성 화면은 sphinx-needs와 StrictDoc 문서를 먼저 빌드해야 나옵니다. 방법은 [traceability/README.md](traceability/README.md)의 "빌드"에 있습니다. 거시 인사이트 화면은 `pip install -r metrics/requirements.txt && python3 scripts/build_metrics.py`를 실행해야 나옵니다.

## 실제 Jira 연결

브라우저에서 Jira를 바로 조회하면 API 토큰이 노출되므로 서버가 필요합니다.

1. `config/jira.json`의 JQL, 링크 이름, 라벨 규칙을 실제 Jira 설정에 맞춥니다.
2. 서버에 환경 변수 `JIRA_BASE_URL`, `JIRA_EMAIL`, `JIRA_API_TOKEN`을 설정합니다. 토큰은 읽기 권한만 있는 계정으로 만듭니다.
3. `HOST=0.0.0.0 node server/server.mjs`로 실행합니다.

서버에는 로그인 기능이 없습니다. 반드시 사내망이나 SSO 프록시 뒤에 두세요.

> **공개 범위**: 이 저장소와 GitHub Pages 사이트는 누구나 볼 수 있습니다. 실제 업무 Jira를 연결하기 전에 비공개 배포 위치를 먼저 정하세요.
