---
module: //body/seat
---

# 시트 메모리

## 요구사항

| ID | 내용 | ASIL | 상태 |
|---|---|---|---|
| SWR-SEA-001 | 운전자마다 시트 위치를 3개까지 저장한다 | QM | 승인 |
| SWR-SEA-002 | 저장한 위치를 불러올 때 5초 안에 이동을 마친다 | QM | 승인 |
| SWR-SEA-003 | 주행 중에는 저장한 위치로 자동 이동하지 않는다 | QM | 승인 |
| SWR-SEA-004 | 스마트키로 운전자를 구분해 프로필을 고른다 | QM | 승인 |
| SWR-SEA-005 | 이동 중 전류가 기준을 넘으면 멈춘다 | QM | 승인 |

## 코드

| 위치 | 요구사항 |
|---|---|
| monorepo/body/seat/src/seat_core.c:save_profile | SWR-SEA-001@44f3c63e |
| monorepo/body/seat/src/seat_core.c:recall_profile | SWR-SEA-002@355a4dad |
| monorepo/body/seat/src/seat_input.c:check_motion | SWR-SEA-003@a50d9085 |
| monorepo/body/seat/src/seat_output.c:stop_on_load | SWR-SEA-005@c2f98d84 |

## 단위테스트

| 타깃 | 테스트 | 요구사항 |
|---|---|---|
| //body/seat:test_core | 프로필 저장 | SWR-SEA-001@44f3c63e |
| //body/seat:test_core | 프로필 불러오기 | SWR-SEA-002@355a4dad |
| //body/seat:test_output | 과부하 정지 | SWR-SEA-005@c2f98d84 |

## 조치

| 대상 | 누락 | 처리 | 담당 | 기한 | 티켓 | 메모 |
|---|---|---|---|---|---|---|
| SWR-SEA-004 | 단위검증 누락 | 조치 중 | yoon.ar | 2027-01-15 | SWD-10882 |  |
| SWR-SEA-004 | 구현 누락 | 조치 중 | yoon.ar | 2027-01-15 | SWD-10882 | CR-1088에서 구현 예정 |

## 이력

| 날짜 | 요구사항 | 추적 완료 | 누락 |
|---|---|---|---|
| 2026-10-05 | 5 | 1 | 5 |
| 2026-10-12 | 5 | 1 | 5 |
| 2026-10-19 | 5 | 1 | 5 |
| 2026-10-26 | 5 | 1 | 5 |
| 2026-11-02 | 5 | 1 | 5 |
| 2026-11-09 | 5 | 1 | 5 |
| 2026-11-16 | 5 | 1 | 5 |
| 2026-11-23 | 5 | 2 | 4 |
| 2026-11-30 | 5 | 2 | 4 |
| 2026-12-07 | 5 | 2 | 4 |
| 2026-12-14 | 5 | 3 | 3 |
