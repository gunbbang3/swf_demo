---
module: //adas/lane_keep
---

# 차선 유지 보조

## 요구사항

| ID | 내용 | ASIL | 상태 |
|---|---|---|---|
| SWR-LKA-001 | 차로 중앙에서 벗어난 거리를 20 ms마다 계산한다 | D | 승인 |
| SWR-LKA-002 | 조향 보조 토크를 3 Nm 이하로 제한한다 | D | 승인 |
| SWR-LKA-003 | 운전자가 조향하면 100 ms 안에 보조를 멈춘다 | D | 승인 |
| SWR-LKA-004 | 차선 인식 신뢰도가 기준보다 낮으면 보조를 해제한다 | D | 승인 |
| SWR-LKA-005 | 곡률 반경 250 m 미만에서는 보조를 시작하지 않는다 | D | 승인 |
| SWR-LKA-006 | 토크 명령과 측정값이 0.5 Nm 넘게 다르면 고장으로 판정한다 | D | 승인 |
| SWR-LKA-007 | 보조 상태가 바뀌면 계기판에 알린다 | B | 승인 |
| SWR-LKA-008 | 센서 입력의 순번이 건너뛰면 해당 입력을 버린다 | D | 승인 |

## 코드

| 위치 | 요구사항 |
|---|---|
| monorepo/adas/lane_keep/src/lane_keep_core.c:compute_offset | SWR-LKA-001@eddd3369 |
| monorepo/adas/lane_keep/src/lane_keep_output.c:limit_torque | SWR-LKA-002@6c746e07 |
| monorepo/adas/lane_keep/src/lane_keep_input.c:detect_override | SWR-LKA-003@ee2fca9a |
| monorepo/adas/lane_keep/src/lane_keep_input.c:check_confidence | SWR-LKA-004@86247d74 |
| monorepo/adas/lane_keep/src/lane_keep_core.c:check_curvature | SWR-LKA-005@90f2d51b |
| monorepo/adas/lane_keep/src/lane_keep_diag.c:monitor_torque | SWR-LKA-006@3d1c7d5f |
| monorepo/adas/lane_keep/src/lane_keep_output.c:publish_state | SWR-LKA-007@c547c83f |
| monorepo/adas/lane_keep/src/lane_keep_input.c:check_sequence | SWR-LKA-008@f5802ef2 |

## 단위테스트

| 타깃 | 테스트 | 요구사항 |
|---|---|---|
| //adas/lane_keep:test_core | 이탈 거리 | SWR-LKA-001@eddd3369 |
| //adas/lane_keep:test_output | 토크 제한 | SWR-LKA-002@6c746e07 |
| //adas/lane_keep:test_input | 운전자 개입 | SWR-LKA-003@ee2fca9a |
| //adas/lane_keep:test_input | 신뢰도 저하 | SWR-LKA-004@86247d74 |
| //adas/lane_keep:test_core | 곡률 조건 | SWR-LKA-005@90f2d51b |
| //adas/lane_keep:test_diag | 토크 감시 | SWR-LKA-006@3d1c7d5f |
| //adas/lane_keep:test_output | 상태 알림 | SWR-LKA-007@c547c83f |
| //adas/lane_keep:test_core | 차선 폭 변화 |  |

## 조치

| 대상 | 누락 | 처리 | 담당 | 기한 | 티켓 | 메모 |
|---|---|---|---|---|---|---|
| SWR-LKA-008 | 단위검증 누락 | 조치 중 | choi.mk | 2026-12-19 | SWD-10606 |  |

## 이력

| 날짜 | 요구사항 | 추적 완료 | 누락 |
|---|---|---|---|
| 2026-10-05 | 6 | 3 | 6 |
| 2026-10-12 | 6 | 3 | 6 |
| 2026-10-19 | 7 | 4 | 5 |
| 2026-10-26 | 7 | 5 | 4 |
| 2026-11-02 | 7 | 5 | 4 |
| 2026-11-09 | 7 | 5 | 4 |
| 2026-11-16 | 7 | 5 | 4 |
| 2026-11-23 | 7 | 6 | 3 |
| 2026-11-30 | 8 | 6 | 3 |
| 2026-12-07 | 8 | 6 | 3 |
| 2026-12-14 | 8 | 6 | 3 |
