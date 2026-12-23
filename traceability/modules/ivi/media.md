---
module: //ivi/media
---

# 미디어 · 블루투스

## 요구사항

| ID | 내용 | ASIL | 상태 |
|---|---|---|---|
| SWR-MED-001 | 블루투스 기기를 5대까지 기억한다 | QM | 승인 |
| SWR-MED-002 | 재생 중인 곡의 제목과 앨범을 표시한다 | QM | 승인 |
| SWR-MED-003 | 후진 기어를 넣으면 음량을 줄인다 | QM | 승인 |
| SWR-MED-004 | 통화가 오면 재생을 멈추고 끝나면 이어서 재생한다 | QM | 승인 |
| SWR-MED-005 | 연결이 끊기면 10초 동안 다시 연결을 시도한다 | QM | 승인 |

## 코드

| 위치 | 요구사항 |
|---|---|
| monorepo/ivi/media/src/media_core.c:store_devices | SWR-MED-001@0de1f73e |
| monorepo/ivi/media/src/media_input.c:read_metadata | SWR-MED-002@6794c3af |
| monorepo/ivi/media/src/media_output.c:duck_volume | SWR-MED-003@1873a4d4 |
| monorepo/ivi/media/src/media_input.c:handle_call | SWR-MED-004@3d0b4430 |
| monorepo/ivi/media/src/media_input.c:parse_avrcp_ext |  |

## 단위테스트

| 타깃 | 테스트 | 요구사항 |
|---|---|---|
| //ivi/media:test_core | 기기 목록 | SWR-MED-001@0de1f73e |
| //ivi/media:test_output | 음량 제어 | SWR-MED-003@1873a4d4 |
| //ivi/media:test_input | 통화 전환 | SWR-MED-004@3d0b4430 |

## 조치

| 대상 | 누락 | 처리 | 담당 | 기한 | 티켓 | 메모 |
|---|---|---|---|---|---|---|
| SWR-MED-002 | 단위검증 누락 | 조치 중 | - | 2026-12-26 | SWD-10403 |  |

## 이력

| 날짜 | 요구사항 | 추적 완료 | 누락 |
|---|---|---|---|
| 2026-10-05 | 4 | 1 | 6 |
| 2026-10-12 | 4 | 1 | 6 |
| 2026-10-19 | 4 | 1 | 6 |
| 2026-10-26 | 4 | 1 | 6 |
| 2026-11-02 | 4 | 1 | 6 |
| 2026-11-09 | 4 | 1 | 6 |
| 2026-11-16 | 5 | 1 | 6 |
| 2026-11-23 | 5 | 1 | 6 |
| 2026-11-30 | 5 | 1 | 6 |
| 2026-12-07 | 5 | 2 | 5 |
| 2026-12-14 | 5 | 3 | 4 |
