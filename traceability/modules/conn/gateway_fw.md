---
module: //conn/gateway_fw
---

# CAN 게이트웨이

## 요구사항

| ID | 내용 | ASIL | 상태 |
|---|---|---|---|
| SWR-GWF-001 | 허용 목록에 없는 CAN ID는 전달하지 않는다 | C | 승인 |
| SWR-GWF-002 | 메시지 빈도가 정한 한도를 넘으면 차단한다 | C | 승인 |
| SWR-GWF-003 | 도메인 사이 전달 지연을 2 ms 이하로 유지한다 | C | 승인 |
| SWR-GWF-004 | 차단한 메시지의 ID와 횟수를 기록한다 | QM | 승인 |
| SWR-GWF-005 | 필터 규칙의 서명이 맞지 않으면 이전 규칙을 쓴다 | C | 승인 |
| SWR-GWF-006 | 진단 세션에서만 규칙을 바꿀 수 있다 | C | 승인 |
| SWR-GWF-007 | 버스 오프가 되면 100 ms 뒤 복구를 시도한다 | C | 승인 |
| SWR-GWF-008 | 규칙을 바꾸는 동안에도 안전 관련 메시지는 계속 전달한다 | C | 승인 |

## 코드

| 위치 | 요구사항 |
|---|---|
| monorepo/conn/gateway_fw/src/gateway_fw_core.c:filter_id | SWR-GWF-001@24256f1c |
| monorepo/conn/gateway_fw/src/gateway_fw_core.c:limit_rate | SWR-GWF-002@b0bb55d6 |
| monorepo/conn/gateway_fw/src/gateway_fw_core.c:route_frame | SWR-GWF-003@76f7dceb |
| monorepo/conn/gateway_fw/src/gateway_fw_diag.c:log_blocked | SWR-GWF-004@65e486a3 |
| monorepo/conn/gateway_fw/src/gateway_fw_config.c:verify_rules | SWR-GWF-005@1f6f5bb6 |
| monorepo/conn/gateway_fw/src/gateway_fw_config.c:check_session | SWR-GWF-006@4f9b4ec7 |
| monorepo/conn/gateway_fw/src/gateway_fw_diag.c:recover_bus | SWR-GWF-007@79f1e9c2 |

## 단위테스트

| 타깃 | 테스트 | 요구사항 |
|---|---|---|
| //conn/gateway_fw:test_core | 허용 목록 | SWR-GWF-001@24256f1c |
| //conn/gateway_fw:test_core | 빈도 제한 | SWR-GWF-002@b0bb55d6 |
| //conn/gateway_fw:test_core | 전달 지연 | SWR-GWF-003@76f7dceb |
| //conn/gateway_fw:test_diag | 차단 기록 | SWR-GWF-004@65e486a3 |
| //conn/gateway_fw:test_config | 세션 확인 | SWR-GWF-006@4f9b4ec7 |
| //conn/gateway_fw:test_diag | 버스 복구 | SWR-GWF-007@79f1e9c2 |
| //conn/gateway_fw:test_core | 긴 프레임 처리 | SWR-GWF-099@5d0c91ae |

## 조치

| 대상 | 누락 | 처리 | 담당 | 기한 | 티켓 | 메모 |
|---|---|---|---|---|---|---|
| SWR-GWF-005 | 단위검증 누락 | 조치 중 | oh.sb | 2026-12-17 | SWD-10922 | 테스트용 서명 키 필요 |

## 이력

| 날짜 | 요구사항 | 추적 완료 | 누락 |
|---|---|---|---|
| 2026-10-05 | 8 | 2 | 8 |
| 2026-10-12 | 8 | 1 | 9 |
| 2026-10-19 | 8 | 1 | 9 |
| 2026-10-26 | 8 | 1 | 9 |
| 2026-11-02 | 8 | 1 | 9 |
| 2026-11-09 | 8 | 1 | 9 |
| 2026-11-16 | 8 | 1 | 9 |
| 2026-11-23 | 8 | 1 | 9 |
| 2026-11-30 | 8 | 2 | 8 |
| 2026-12-07 | 8 | 3 | 7 |
| 2026-12-14 | 8 | 4 | 6 |
