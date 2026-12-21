# SW Factory Dashboard

Jira 배포 task 계층과 코드베이스의 OWNERS 파일을 읽어 프로젝트 진행 상황을 보여주는 대시보드입니다.
샘플 구현이며, 이 GitHub 저장소가 Perforce trunk 역할을 대신합니다.

## 구성

| 경로 | 내용 |
|---|---|
| `site/` | 대시보드 (정적 HTML). `site/data/*.json`을 읽어 그립니다 |
| `scripts/collect_jira.py` | Jira Cloud → `site/data/jira.json` |
| `scripts/collect_owners.py` | `monorepo/**/OWNERS` → `site/data/catalog.json` |
| `scripts/seed_jira.py` | 샘플 데이터를 Jira 프로젝트에 생성 |
| `monorepo/` | 샘플 모노레포. 디렉토리별 OWNERS 파일과 Bazel 패키지 |
| `site/data/metrics.json` | DORA·OKR 수치 (샘플. Buildkite 연동 전) |
| `config/jira.json` | 이슈 유형, 링크 이름, 라벨 규칙 |
| `.github/workflows/dashboard.yml` | 매일 06:00 KST 수집 후 GitHub Pages 배포 |

## Jira 데이터 규칙

```
배포 task (Task, label deployment-task, 기한 = 목표일)
 ├─ contains → smoketest epic (Epic, label smoketest)   ← 배포 task마다 반드시 1개
 │              └─ parent → 통합검증 task (label integration-verification, nightly 1회 = 1개)
 └─ contains → CR epic (Epic, label cr)
                └─ parent → SW 개발 task (label sw-dev, 포인트 = Story point 또는 label pt:N)
```

- CR epic 라벨: `team:`, `asil:`, `stage:`(backlog/analysis/dev/review/verify/done), `ci:pass|fail`, `mod:경로`, `blocked`, `stage-since:YYYY-MM-DD`
- 배포 task 라벨: `domain:`, `vel:N`(주간 완료 포인트를 직접 지정할 때)
- 통합검증 task 설명에 한 줄씩: `date`, `result`, `passed`, `total`, `crs`, `cl`, `duration_h`, `cause`
- 실제 Jira에 전용 이슈 유형(예: "Deployment Task", "통합검증 task")이 있으면 `config/jira.json`의 JQL만 바꾸면 됩니다.

## 설정

1. Jira API 토큰 발급: https://id.atlassian.com/manage-profile/security/api-tokens
2. 저장소 Settings → Secrets and variables → Actions에 `JIRA_BASE_URL`, `JIRA_EMAIL`, `JIRA_API_TOKEN` 등록
3. Settings → Pages → Source를 **GitHub Actions**로 설정
4. Actions 탭에서 워크플로를 수동 실행하거나 다음 nightly를 기다립니다

시크릿이 없으면 수집기는 `seed/sample.json` 샘플로 사이트를 만듭니다.

> **공개 범위**: 저장소가 비공개여도 GitHub Pages 사이트는 기본적으로 누구나 볼 수 있습니다(접근 제한은 GitHub Enterprise Cloud 필요). 실제 업무 Jira를 연결하기 전에 배포 위치를 먼저 정하세요.

## 로컬 실행

```
python3 scripts/collect_jira.py      # JIRA_* 환경 변수가 없으면 샘플
python3 scripts/collect_owners.py
cd site && python3 -m http.server 8000
```

## Jira에 샘플 만들기

Actions 탭의 **Seed Jira sample data** 워크플로를 수동 실행하면 됩니다(위 시크릿 사용). 로컬에서는:

```
JIRA_BASE_URL=https://<site>.atlassian.net JIRA_EMAIL=... JIRA_API_TOKEN=... \
  python3 scripts/seed_jira.py --project SWF
```

"Contains" 링크 유형이 없으면 만듭니다 (Jira 관리자 권한 필요). 모든 샘플 이슈에는 `swf-seed` 라벨이 붙습니다.
