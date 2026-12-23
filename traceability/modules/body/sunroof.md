---
module: //body/sunroof
---

# 선루프

## 요구사항

| ID | 내용 | ASIL | 상태 |
|---|---|---|---|
| SWR-SRF-001 | 닫히는 중 100 N이 넘는 힘을 감지하면 멈추고 다시 연다 | B | 승인 |
| SWR-SRF-002 | 다시 열 때 200 mm 이상 움직인다 | B | 승인 |
| SWR-SRF-003 | 시동을 끄면 10분 뒤 동작을 막는다 | B | 승인 |
| SWR-SRF-004 | 비가 감지되면 자동으로 닫는다 | QM | 승인 |
| SWR-SRF-005 | 위치 센서가 고장이면 원터치 닫힘을 막는다 | B | 승인 |

## 코드

| 위치 | 요구사항 |
|---|---|
| monorepo/body/sunroof/src/sunroof_core.c:detect_pinch | SWR-SRF-001@3baaf8e7 |
| monorepo/body/sunroof/src/sunroof_output.c:reverse_open | SWR-SRF-002@137f74e0 |
| monorepo/body/sunroof/src/sunroof_input.c:check_power_mode | SWR-SRF-003@26eb7ec0 |
| monorepo/body/sunroof/src/sunroof_core.c:close_on_rain | SWR-SRF-004@9e47029e |
| monorepo/body/sunroof/src/sunroof_diag.c:check_position | SWR-SRF-005@8cbcbfb7 |

## 단위테스트

| 타깃 | 테스트 | 요구사항 |
|---|---|---|
| //body/sunroof:test_core | 끼임 감지 | SWR-SRF-001@3baaf8e7 |
| //body/sunroof:test_output | 반전 이동 | SWR-SRF-002@137f74e0 |
| //body/sunroof:test_input | 전원 조건 | SWR-SRF-003@26eb7ec0 |
| //body/sunroof:test_core | 우천 닫힘 | SWR-SRF-004@9e47029e |

## 조치

| 대상 | 누락 | 처리 | 담당 | 기한 | 티켓 | 메모 |
|---|---|---|---|---|---|---|
| SWR-SRF-001 | 재확인 필요 | 조치 중 | jung.wj | 2026-12-22 | SWD-10853 | 끼임 힘 기준 변경 |

## 이력

| 날짜 | 요구사항 | 추적 완료 | 누락 |
|---|---|---|---|
| 2026-10-05 | 3 | 1 | 4 |
| 2026-10-12 | 3 | 1 | 4 |
| 2026-10-19 | 3 | 1 | 4 |
| 2026-10-26 | 3 | 1 | 4 |
| 2026-11-02 | 4 | 1 | 4 |
| 2026-11-09 | 4 | 2 | 3 |
| 2026-11-16 | 4 | 2 | 3 |
| 2026-11-23 | 4 | 2 | 3 |
| 2026-11-30 | 5 | 2 | 3 |
| 2026-12-07 | 5 | 2 | 3 |
| 2026-12-14 | 5 | 2 | 3 |
