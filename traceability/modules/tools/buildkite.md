---
module: //tools/buildkite
---

# Buildkite 파이프라인

## 요구사항

| ID | 내용 | ASIL | 상태 |
|---|---|---|---|
| SWR-BKT-001 | 바뀐 파일에 영향을 받는 타깃만 테스트한다 | TCL | 승인 |
| SWR-BKT-002 | 타깃을 찾지 못하면 전체를 테스트한다 | TCL | 승인 |
| SWR-BKT-003 | 실패한 단계의 로그를 90일 동안 보관한다 | TCL | 승인 |

## 코드

| 위치 | 요구사항 |
|---|---|
| monorepo/tools/buildkite/src/buildkite_core.c:select_targets | SWR-BKT-001@a8b212d3 |
| monorepo/tools/buildkite/src/buildkite_core.c:fallback_all | SWR-BKT-002@3046343b |
| monorepo/tools/buildkite/src/buildkite_output.c:store_logs | SWR-BKT-003@b4677791 |

## 단위테스트

| 타깃 | 테스트 | 요구사항 |
|---|---|---|
| //tools/buildkite:test_core | 타깃 선택 | SWR-BKT-001@a8b212d3 |
| //tools/buildkite:test_core | 전체 실행 | SWR-BKT-002@3046343b |

## 조치

| 대상 | 누락 | 처리 | 담당 | 기한 | 티켓 | 메모 |
|---|---|---|---|---|---|---|
| SWR-BKT-003 | 단위검증 누락 | 예외 승인 | bae.ys | - | - | Buildkite 보관 설정으로 확인 |

## 이력

| 날짜 | 요구사항 | 추적 완료 | 누락 |
|---|---|---|---|
| 2026-10-05 | 3 | 1 | 2 |
| 2026-10-12 | 3 | 1 | 2 |
| 2026-10-19 | 3 | 1 | 2 |
| 2026-10-26 | 3 | 1 | 2 |
| 2026-11-02 | 3 | 1 | 2 |
| 2026-11-09 | 3 | 1 | 2 |
| 2026-11-16 | 3 | 1 | 2 |
| 2026-11-23 | 3 | 1 | 2 |
| 2026-11-30 | 3 | 2 | 1 |
| 2026-12-07 | 3 | 3 | 0 |
| 2026-12-14 | 3 | 3 | 0 |
