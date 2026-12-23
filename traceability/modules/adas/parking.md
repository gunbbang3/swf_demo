---
module: //adas/parking
---

# 주차 보조

## 요구사항

| ID | 내용 | ASIL | 상태 |
|---|---|---|---|
| SWR-PRK-001 | 초음파 센서 12개로 장애물 거리를 50 ms마다 계산한다 | B | 승인 |
| SWR-PRK-002 | 장애물이 30 cm 안에 있으면 정지를 요청한다 | B | 승인 |
| SWR-PRK-003 | 센서 간섭으로 튄 값을 3회 연속 확인한 뒤 반영한다 | B | 승인 |
| SWR-PRK-004 | 센서 고장이면 해당 구역을 사용 불가로 표시한다 | B | 승인 |
| SWR-PRK-005 | 주차 속도가 10 km/h를 넘으면 기능을 끈다 | B | 승인 |
| SWR-PRK-006 | 접근 경고음 간격을 거리에 따라 바꾼다 | QM | 승인 |
| SWR-PRK-007 | 주차선 인식 결과를 화면에 겹쳐 표시한다 | B | 폐기 |

## 코드

| 위치 | 요구사항 |
|---|---|
| monorepo/adas/parking/src/parking_input.c:measure_distance | SWR-PRK-001@94aab495 |
| monorepo/adas/parking/src/parking_output.c:request_stop | SWR-PRK-002@8827e9f3 |
| monorepo/adas/parking/src/parking_core.c:filter_echo | SWR-PRK-003@1a00bb57 |
| monorepo/adas/parking/src/parking_diag.c:mark_unavailable | SWR-PRK-004@7abe4b30 |
| monorepo/adas/parking/src/parking_core.c:check_speed | SWR-PRK-005@bf1c6281 |
| monorepo/adas/parking/src/parking_output.c:set_chime | SWR-PRK-006@9988e1af |
| monorepo/adas/parking/src/parking_output.c:draw_lines | SWR-PRK-007@64088eaa |

## 단위테스트

| 타깃 | 테스트 | 요구사항 |
|---|---|---|
| //adas/parking:test_input | 거리 계산 | SWR-PRK-001@94aab495 |
| //adas/parking:test_output | 정지 요청 | SWR-PRK-002@8827e9f3 |
| //adas/parking:test_core | 간섭 제거 | SWR-PRK-003@1a00bb57 |
| //adas/parking:test_diag | 센서 고장 | SWR-PRK-004@7abe4b30 |
| //adas/parking:test_core | 속도 조건 | SWR-PRK-005@bf1c6281 |
| //adas/parking:test_output | 경고음 | SWR-PRK-006@9988e1af |

## 조치

등록된 조치가 없습니다.

## 이력

| 날짜 | 요구사항 | 추적 완료 | 누락 |
|---|---|---|---|
| 2026-10-05 | 4 | 2 | 5 |
| 2026-10-12 | 5 | 3 | 4 |
| 2026-10-19 | 5 | 3 | 4 |
| 2026-10-26 | 5 | 3 | 4 |
| 2026-11-02 | 5 | 4 | 3 |
| 2026-11-09 | 5 | 4 | 3 |
| 2026-11-16 | 5 | 4 | 3 |
| 2026-11-23 | 6 | 4 | 3 |
| 2026-11-30 | 6 | 5 | 2 |
| 2026-12-07 | 6 | 5 | 2 |
| 2026-12-14 | 6 | 5 | 2 |
