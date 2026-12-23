---
module: //ivi/navigation
---

# 내비게이션

## 요구사항

| ID | 내용 | ASIL | 상태 |
|---|---|---|---|
| SWR-NAV-001 | 경로를 벗어나면 3초 안에 다시 탐색한다 | QM | 승인 |
| SWR-NAV-002 | 터널에서는 차속으로 위치를 추정한다 | QM | 승인 |
| SWR-NAV-003 | 지도 데이터는 백그라운드에서 갱신한다 | QM | 승인 |
| SWR-NAV-004 | 교통 정보가 없으면 저장된 평균 속도를 쓴다 | QM | 승인 |
| SWR-NAV-005 | 목적지 기록은 사용자가 지울 수 있다 | QM | 승인 |

## 코드

| 위치 | 요구사항 |
|---|---|
| monorepo/ivi/navigation/src/navigation_core.c:reroute | SWR-NAV-001@a5bd1be9 |
| monorepo/ivi/navigation/src/navigation_core.c:estimate_position | SWR-NAV-002@f71ba478 |
| monorepo/ivi/navigation/src/navigation_config.c:update_map | SWR-NAV-003@88233c61 |
| monorepo/ivi/navigation/src/navigation_core.c:fallback_speed | SWR-NAV-004@4108e68c |
| monorepo/ivi/navigation/src/navigation_output.c:clear_history | SWR-NAV-005@952fd2fd |

## 단위테스트

| 타깃 | 테스트 | 요구사항 |
|---|---|---|
| //ivi/navigation:test_core | 재탐색 | SWR-NAV-001@a5bd1be9 |
| //ivi/navigation:test_core | 위치 추정 | SWR-NAV-002@f71ba478 |
| //ivi/navigation:test_config | 지도 갱신 | SWR-NAV-003@88233c61 |
| //ivi/navigation:test_output | 기록 삭제 | SWR-NAV-005@952fd2fd |

## 조치

| 대상 | 누락 | 처리 | 담당 | 기한 | 티켓 | 메모 |
|---|---|---|---|---|---|---|
| SWR-NAV-004 | 단위검증 누락 | 조치 중 | seo.hn | 2026-12-16 | SWD-10212 |  |

## 이력

| 날짜 | 요구사항 | 추적 완료 | 누락 |
|---|---|---|---|
| 2026-10-05 | 4 | 2 | 3 |
| 2026-10-12 | 4 | 2 | 3 |
| 2026-10-19 | 4 | 2 | 3 |
| 2026-10-26 | 4 | 1 | 4 |
| 2026-11-02 | 4 | 2 | 3 |
| 2026-11-09 | 5 | 3 | 2 |
| 2026-11-16 | 5 | 3 | 2 |
| 2026-11-23 | 5 | 4 | 1 |
| 2026-11-30 | 5 | 4 | 1 |
| 2026-12-07 | 5 | 4 | 1 |
| 2026-12-14 | 5 | 4 | 1 |
