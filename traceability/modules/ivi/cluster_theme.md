---
module: //ivi/cluster_theme
---

# 클러스터 테마

## 요구사항

| ID | 내용 | ASIL | 상태 |
|---|---|---|---|
| SWR-CTH-001 | 운전 모드에 맞춰 계기판 테마를 바꾼다 | QM | 승인 |
| SWR-CTH-002 | 경고등 색은 테마와 관계없이 고정한다 | QM | 승인 |
| SWR-CTH-003 | 테마를 바꾸는 동안 속도 표시가 끊기지 않는다 | QM | 승인 |
| SWR-CTH-004 | 사용자가 고른 테마를 다시 시동해도 유지한다 | QM | 승인 |
| SWR-CTH-005 | 야간에는 밝기를 자동으로 낮춘다 | QM | 검토 중 |

## 코드

| 위치 | 요구사항 |
|---|---|
| monorepo/ivi/cluster_theme/src/cluster_theme_core.c:apply_theme | SWR-CTH-001@12366902 |
| monorepo/ivi/cluster_theme/src/cluster_theme_core.c:keep_telltale | SWR-CTH-002@90cea85b |
| monorepo/ivi/cluster_theme/src/cluster_theme_output.c:swap_layer | SWR-CTH-003@45124ddc |
| monorepo/ivi/cluster_theme/src/cluster_theme_config.c:save_theme | SWR-CTH-004@fa36be0b |

## 단위테스트

| 타깃 | 테스트 | 요구사항 |
|---|---|---|
| //ivi/cluster_theme:test_core | 테마 전환 | SWR-CTH-001@12366902 |
| //ivi/cluster_theme:test_core | 경고등 색 | SWR-CTH-002@90cea85b |
| //ivi/cluster_theme:test_config | 설정 유지 | SWR-CTH-004@fa36be0b |

## 조치

| 대상 | 누락 | 처리 | 담당 | 기한 | 티켓 | 메모 |
|---|---|---|---|---|---|---|
| SWR-CTH-003 | 단위검증 누락 | 예외 승인 | kim.dy | - | - | 화면 녹화로 통합시험에서 확인 |

## 이력

| 날짜 | 요구사항 | 추적 완료 | 누락 |
|---|---|---|---|
| 2026-10-05 | 3 | 1 | 3 |
| 2026-10-12 | 3 | 1 | 3 |
| 2026-10-19 | 3 | 1 | 3 |
| 2026-10-26 | 3 | 2 | 2 |
| 2026-11-02 | 3 | 1 | 3 |
| 2026-11-09 | 4 | 1 | 3 |
| 2026-11-16 | 4 | 1 | 3 |
| 2026-11-23 | 4 | 2 | 2 |
| 2026-11-30 | 4 | 3 | 1 |
| 2026-12-07 | 4 | 3 | 1 |
| 2026-12-14 | 4 | 3 | 1 |
