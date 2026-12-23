---
module: //conn/log_uploader
---

# 차량 로그 업로드

## 요구사항

| ID | 내용 | ASIL | 상태 |
|---|---|---|---|
| SWR-LOG-001 | 로그를 압축해 하루 한 번 업로드한다 | QM | 승인 |
| SWR-LOG-002 | 업로드가 실패하면 다음 연결 때 이어서 보낸다 | QM | 승인 |
| SWR-LOG-003 | 로그에서 위치와 전화번호를 지운다 | QM | 승인 |
| SWR-LOG-004 | 저장 공간이 10% 미만이면 오래된 로그부터 지운다 | QM | 승인 |

## 코드

| 위치 | 요구사항 |
|---|---|
| monorepo/conn/log_uploader/src/log_uploader_core.c:upload_daily | SWR-LOG-001@95c30036 |
| monorepo/conn/log_uploader/src/log_uploader_core.c:resume_upload | SWR-LOG-002@d1c620e7 |
| monorepo/conn/log_uploader/src/log_uploader_core.c:mask_personal | SWR-LOG-003@5ff073ec |
| monorepo/conn/log_uploader/src/log_uploader_output.c:trim_storage | SWR-LOG-004@19d9b110 |
| monorepo/conn/log_uploader/src/log_uploader_config.c:debug_dump |  |

## 단위테스트

| 타깃 | 테스트 | 요구사항 |
|---|---|---|
| //conn/log_uploader:test_core | 업로드 주기 | SWR-LOG-001@95c30036 |
| //conn/log_uploader:test_core | 이어 보내기 | SWR-LOG-002@d1c620e7 |
| //conn/log_uploader:test_output | 공간 정리 | SWR-LOG-004@19d9b110 |

## 조치

등록된 조치가 없습니다.

## 이력

| 날짜 | 요구사항 | 추적 완료 | 누락 |
|---|---|---|---|
| 2026-10-05 | 4 | 1 | 4 |
| 2026-10-12 | 4 | 1 | 4 |
| 2026-10-19 | 4 | 1 | 4 |
| 2026-10-26 | 4 | 2 | 3 |
| 2026-11-02 | 4 | 1 | 4 |
| 2026-11-09 | 4 | 2 | 3 |
| 2026-11-16 | 4 | 1 | 4 |
| 2026-11-23 | 4 | 1 | 4 |
| 2026-11-30 | 4 | 1 | 4 |
| 2026-12-07 | 4 | 2 | 3 |
| 2026-12-14 | 4 | 2 | 3 |
