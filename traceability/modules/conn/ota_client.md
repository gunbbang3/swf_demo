---
module: //conn/ota_client
---

# OTA 클라이언트

## 요구사항

| ID | 내용 | ASIL | 상태 |
|---|---|---|---|
| SWR-OTA-001 | 업데이트 패키지의 서명을 설치 전에 검증한다 | B | 승인 |
| SWR-OTA-002 | 서명 검증에 실패하면 다운로드를 3회까지 다시 시도한다 | B | 승인 |
| SWR-OTA-003 | 설치 중 전원이 끊기면 이어서 설치한다 | B | 승인 |
| SWR-OTA-004 | 설치에 실패하면 이전 버전으로 되돌린다 | B | 승인 |
| SWR-OTA-005 | 주차 상태가 아니면 설치를 시작하지 않는다 | B | 승인 |
| SWR-OTA-006 | 차등 패키지를 적용한 뒤 전체 이미지의 해시를 확인한다 | B | 승인 |
| SWR-OTA-007 | 설치 결과와 버전을 서버에 보고한다 | QM | 승인 |

## 코드

| 위치 | 요구사항 |
|---|---|
| monorepo/conn/ota_client/src/ota_client_core.c:verify_signature | SWR-OTA-001@2ebc6ff5 |
| monorepo/conn/ota_client/src/ota_client_diag.c:retry_download | SWR-OTA-002@4237809b |
| monorepo/conn/ota_client/src/ota_client_output.c:resume_install | SWR-OTA-003@3068ccd9 |
| monorepo/conn/ota_client/src/ota_client_core.c:rollback | SWR-OTA-004@0aa7d901 |
| monorepo/conn/ota_client/src/ota_client_input.c:check_parked | SWR-OTA-005@f2e29c1b |
| monorepo/conn/ota_client/src/ota_client_core.c:verify_image | SWR-OTA-006@3098e51c |
| monorepo/conn/ota_client/src/ota_client_output.c:report_result | SWR-OTA-007@daa8cc57 |

## 단위테스트

| 타깃 | 테스트 | 요구사항 |
|---|---|---|
| //conn/ota_client:test_core | 서명 검증 | SWR-OTA-001@2ebc6ff5 |
| //conn/ota_client:test_diag | 재시도 | SWR-OTA-002@4237809b |
| //conn/ota_client:test_output | 오류 복구 | SWR-OTA-003@3068ccd9 |
| //conn/ota_client:test_core | 롤백 | SWR-OTA-004@0aa7d901 |
| //conn/ota_client:test_input | 설치 조건 | SWR-OTA-005@f2e29c1b |
| //conn/ota_client:test_output | 결과 보고 | SWR-OTA-007@daa8cc57 |

## 조치

| 대상 | 누락 | 처리 | 담당 | 기한 | 티켓 | 메모 |
|---|---|---|---|---|---|---|
| SWR-OTA-006 | 단위검증 누락 | 조치 중 | kang.mj | 2026-12-24 | SWD-10463 |  |

## 이력

| 날짜 | 요구사항 | 추적 완료 | 누락 |
|---|---|---|---|
| 2026-10-05 | 5 | 2 | 5 |
| 2026-10-12 | 5 | 3 | 4 |
| 2026-10-19 | 5 | 4 | 3 |
| 2026-10-26 | 5 | 4 | 3 |
| 2026-11-02 | 5 | 5 | 2 |
| 2026-11-09 | 5 | 5 | 2 |
| 2026-11-16 | 5 | 5 | 2 |
| 2026-11-23 | 6 | 5 | 3 |
| 2026-11-30 | 6 | 5 | 3 |
| 2026-12-07 | 7 | 5 | 3 |
| 2026-12-14 | 7 | 5 | 3 |
