---
module: //body/door
---

# 도어 모듈

## 요구사항

| ID | 내용 | ASIL | 상태 |
|---|---|---|---|
| SWR-DOR-001 | 주행 속도 5 km/h를 넘으면 문을 자동으로 잠근다 | A | 승인 |
| SWR-DOR-002 | 충돌 신호를 받으면 200 ms 안에 모든 문의 잠금을 푼다 | A | 승인 |
| SWR-DOR-003 | 어린이 잠금이 켜지면 뒷문 안쪽 손잡이를 무시한다 | A | 승인 |
| SWR-DOR-004 | 도어 모듈은 대기 상태에서 0.3 mA 이하를 쓴다 | QM | 승인 |
| SWR-DOR-005 | 잠금 모터가 1초 넘게 돌면 전원을 끊는다 | A | 승인 |
| SWR-DOR-006 | 문 열림 상태를 CAN으로 100 ms마다 보낸다 | QM | 승인 |

## 코드

| 위치 | 요구사항 |
|---|---|
| monorepo/body/door/src/door_core.c:auto_lock | SWR-DOR-001@3dbfc45b |
| monorepo/body/door/src/door_core.c:crash_unlock | SWR-DOR-002@f0452cf3 |
| monorepo/body/door/src/door_input.c:check_child_lock | SWR-DOR-003@30b3506f |
| monorepo/body/door/src/door_core.c:enter_sleep | SWR-DOR-004@1253367c |
| monorepo/body/door/src/door_output.c:stop_motor | SWR-DOR-005@9ce29db9 |
| monorepo/body/door/src/door_output.c:publish_status | SWR-DOR-006@44947f82 |

## 단위테스트

| 타깃 | 테스트 | 요구사항 |
|---|---|---|
| //body/door:test_core | 자동 잠금 | SWR-DOR-001@3dbfc45b |
| //body/door:test_core | 충돌 시 해제 | SWR-DOR-002@f0452cf3 |
| //body/door:test_input | 어린이 잠금 | SWR-DOR-003@30b3506f |
| //body/door:test_output | 모터 보호 | SWR-DOR-005@9ce29db9 |
| //body/door:test_output | 상태 송신 | SWR-DOR-006@44947f82 |

## 조치

| 대상 | 누락 | 처리 | 담당 | 기한 | 티켓 | 메모 |
|---|---|---|---|---|---|---|
| SWR-DOR-004 | 단위검증 누락 | 조치 중 | jung.wj | 2026-12-28 | SWD-10803 | 전류 측정 환경 준비 중 |

## 이력

| 날짜 | 요구사항 | 추적 완료 | 누락 |
|---|---|---|---|
| 2026-10-05 | 3 | 1 | 5 |
| 2026-10-12 | 3 | 2 | 4 |
| 2026-10-19 | 4 | 3 | 3 |
| 2026-10-26 | 4 | 4 | 2 |
| 2026-11-02 | 5 | 3 | 3 |
| 2026-11-09 | 5 | 3 | 3 |
| 2026-11-16 | 5 | 4 | 2 |
| 2026-11-23 | 6 | 4 | 2 |
| 2026-11-30 | 6 | 4 | 2 |
| 2026-12-07 | 6 | 4 | 2 |
| 2026-12-14 | 6 | 4 | 2 |
