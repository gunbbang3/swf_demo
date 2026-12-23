---
module: //adas/dms
---

# 운전자 모니터링

## 요구사항

| ID | 내용 | ASIL | 상태 |
|---|---|---|---|
| SWR-DMS-001 | 눈 감김 비율로 졸음 단계를 1초마다 판정한다 | B | 승인 |
| SWR-DMS-002 | 시선이 2초 넘게 전방을 벗어나면 주의 경고를 요청한다 | B | 승인 |
| SWR-DMS-003 | 카메라가 가려지면 5초 안에 기능 제한을 알린다 | B | 승인 |
| SWR-DMS-004 | 선글라스 착용 시 시선 대신 머리 방향으로 판정한다 | B | 승인 |
| SWR-DMS-005 | 운전자 영상은 차량 밖으로 보내지 않는다 | QM | 승인 |
| SWR-DMS-006 | 경고 단계와 근거 값을 30초 동안 보관한다 | QM | 승인 |

## 코드

| 위치 | 요구사항 |
|---|---|
| monorepo/adas/dms/src/dms_core.c:estimate_drowsiness | SWR-DMS-001@11cade63 |
| monorepo/adas/dms/src/dms_core.c:detect_distraction | SWR-DMS-002@99bd60b7 |
| monorepo/adas/dms/src/dms_input.c:check_occlusion | SWR-DMS-003@d85ac558 |
| monorepo/adas/dms/src/dms_core.c:estimate_head_pose | SWR-DMS-004@d1c6a403 |
| monorepo/adas/dms/src/dms_diag.c:store_events | SWR-DMS-006@f878181d |

## 단위테스트

| 타깃 | 테스트 | 요구사항 |
|---|---|---|
| //adas/dms:test_core | 졸음 판정 | SWR-DMS-001@11cade63 |
| //adas/dms:test_core | 시선 이탈 | SWR-DMS-002@99bd60b7 |
| //adas/dms:test_input | 카메라 가림 | SWR-DMS-003@d85ac558 |
| //adas/dms:test_diag | 이벤트 보관 | SWR-DMS-006@f878181d |

## 조치

| 대상 | 누락 | 처리 | 담당 | 기한 | 티켓 | 메모 |
|---|---|---|---|---|---|---|
| SWR-DMS-004 | 단위검증 누락 | 조치 중 | lee.sy | 2026-12-29 | SWD-10674 |  |
| SWR-DMS-001 | 재확인 필요 | 조치 중 | han.yj | 2026-12-24 | SWD-10674 | 졸음 임계값 변경 |
| SWR-DMS-005 | 단위검증 누락 | 예외 승인 | han.yj | - | - | 네트워크 구성 검토로 확인 |

## 이력

| 날짜 | 요구사항 | 추적 완료 | 누락 |
|---|---|---|---|
| 2026-10-05 | 4 | 1 | 5 |
| 2026-10-12 | 5 | 1 | 5 |
| 2026-10-19 | 5 | 1 | 5 |
| 2026-10-26 | 5 | 2 | 4 |
| 2026-11-02 | 5 | 1 | 5 |
| 2026-11-09 | 5 | 1 | 5 |
| 2026-11-16 | 5 | 1 | 5 |
| 2026-11-23 | 6 | 1 | 5 |
| 2026-11-30 | 6 | 1 | 5 |
| 2026-12-07 | 6 | 1 | 5 |
| 2026-12-14 | 6 | 2 | 4 |
