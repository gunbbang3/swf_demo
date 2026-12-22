# SW Factory Dashboard

issue 폴더의 티켓, 코드베이스의 OWNERS 파일, 품질 리포트를 읽어 프로젝트 진행 상황을 보여주는 대시보드입니다.
샘플 구현이며, 이 GitHub 저장소가 Perforce trunk 역할을 대신합니다.

## 구성

| 경로 | 내용 |
|---|---|
| `site/` | 대시보드 (정적 HTML). `site/data/*.json`을 읽어 그립니다 |
| `issue/` | Jira를 대신하는 Markdown 티켓. 형식은 [issue/README.md](issue/README.md) |
| `scripts/collect_issues.py` | `issue/**/*.md` 검사 → `site/data/issues.json` |
| `scripts/collect_owners.py` | `monorepo/**/OWNERS` → `site/data/catalog.json` |
| `quality/` | 모듈별 정적분석·단위테스트·커버리지 리포트(샘플)와 게이트 기준. 형식은 [quality/README.md](quality/README.md) |
| `scripts/collect_quality.py` | `quality/` 검사 → `site/data/quality.json` |
| `monorepo/` | 샘플 모노레포. 디렉토리별 OWNERS 파일과 Bazel 패키지 |
| `site/data/metrics.json` | DORA·OKR 수치 (샘플. Buildkite 연동 전) |
| `scripts/collect_jira.py`, `config/jira.json` | Jira 연결용 수집기와 규칙. 지금은 쓰지 않음 |
| `.github/workflows/dashboard.yml` | `main` 변경 시와 매일 06:00 KST에 수집 후 GitHub Pages 배포 |

## 로컬 실행

```
python3 scripts/collect_issues.py
python3 scripts/collect_owners.py
python3 scripts/collect_quality.py
cd site && python3 -m http.server 8000
```

## 나중에 Jira로 바꾸기

1. 저장소 Settings → Secrets and variables → Actions에 `JIRA_BASE_URL`, `JIRA_EMAIL`, `JIRA_API_TOKEN`을 등록합니다.
2. `config/jira.json`의 JQL, 링크 이름, 라벨 규칙을 실제 Jira 설정에 맞춥니다.
3. 워크플로의 `collect_issues.py`를 `collect_jira.py`로 바꾸고 시크릿을 환경 변수로 넘깁니다.

> **공개 범위**: 이 저장소와 GitHub Pages 사이트는 누구나 볼 수 있습니다. 실제 업무 Jira를 연결하기 전에 비공개 배포 위치를 먼저 정하세요.
