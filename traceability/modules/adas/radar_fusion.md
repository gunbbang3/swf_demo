---
module: //adas/radar_fusion
---

# 전방 레이더 융합

## 요구사항

| ID | 내용 | ASIL | 상태 |
|---|---|---|---|
| SWR-RDF-001 | 레이더 5개의 물체 목록을 40 ms 안에 하나로 융합한다 | D | 승인 |
| SWR-RDF-002 | 융합 거리가 0 m 이하이거나 250 m를 넘으면 고장으로 판정한다 | D | 승인 |
| SWR-RDF-003 | 레이더 입력이 40 ms 넘게 끊기면 해당 레이더를 융합에서 제외한다 | D | 승인 |
| SWR-RDF-004 | 레이더 2개 이상이 고장이면 감속 기능에 사용 불가를 알린다 | D | 승인 |
| SWR-RDF-005 | 같은 물체의 상대 속도 오차를 0.5 m/s 이하로 유지한다 | D | 승인 |
| SWR-RDF-006 | 레이더 장착 각도 보정값의 범위를 부팅할 때 검사한다 | D | 승인 |
| SWR-RDF-007 | 융합 결과에 신뢰도와 생성 시각을 함께 내보낸다 | C | 승인 |
| SWR-RDF-008 | 고장 이력을 진단 코드로 저장한다 | B | 승인 |
| SWR-RDF-009 | 융합 결과의 CRC가 다르면 이전 값을 100 ms까지만 유지한다 | D | 승인 |
| SWR-RDF-010 | 터널에서 융합 가중치를 낮춘다 | D | 검토 중 |

## 코드

| 위치 | 요구사항 |
|---|---|
| monorepo/adas/radar_fusion/src/radar_fusion_core.c:fuse_tracks | SWR-RDF-001@ca5fd3dd |
| monorepo/adas/radar_fusion/src/radar_fusion_core.c:check_range | SWR-RDF-002@9d85c2a5 |
| monorepo/adas/radar_fusion/src/radar_fusion_diag.c:monitor_timeout | SWR-RDF-003@d6f58059 |
| monorepo/adas/radar_fusion/src/radar_fusion_diag.c:report_degraded | SWR-RDF-004@2b68a218 |
| monorepo/adas/radar_fusion/src/radar_fusion_core.c:filter_velocity | SWR-RDF-005@dc6831e1 |
| monorepo/adas/radar_fusion/src/radar_fusion_config.c:check_alignment | SWR-RDF-006@48354c6a |
| monorepo/adas/radar_fusion/src/radar_fusion_output.c:publish_objects | SWR-RDF-007@d02d2dfa |
| monorepo/adas/radar_fusion/src/radar_fusion_diag.c:store_dtc | SWR-RDF-008@7a1102bc |
| monorepo/adas/radar_fusion/src/radar_fusion_core.c:legacy_smooth |  |

## 단위테스트

| 타깃 | 테스트 | 요구사항 |
|---|---|---|
| //adas/radar_fusion:test_core | 융합 주기 | SWR-RDF-001@ca5fd3dd |
| //adas/radar_fusion:test_core | 경계값 | SWR-RDF-002@9d85c2a5 |
| //adas/radar_fusion:test_diag | 타임아웃 | SWR-RDF-003@d6f58059 |
| //adas/radar_fusion:test_core | 속도 필터 | SWR-RDF-005@dc6831e1 |
| //adas/radar_fusion:test_config | 보정값 검사 | SWR-RDF-006@48354c6a |
| //adas/radar_fusion:test_output | 출력 형식 | SWR-RDF-007@d02d2dfa |
| //adas/radar_fusion:test_diag | 진단 코드 저장 | SWR-RDF-008@7a1102bc |

## 조치

| 대상 | 누락 | 처리 | 담당 | 기한 | 티켓 | 메모 |
|---|---|---|---|---|---|---|
| SWR-RDF-004 | 단위검증 누락 | 조치 중 | park.jh | 2026-12-23 | SWD-10634 |  |
| SWR-RDF-009 | 구현 누락 | 조치 중 | lee.sy | 2026-12-30 | SWD-10634 | CRC 처리 방식을 정한 뒤 구현 |
| SWR-RDF-005 | 재확인 필요 | 조치 중 | park.jh | 2026-12-18 | SWD-10634 | 오차 기준 변경 영향 확인 |

## 이력

| 날짜 | 요구사항 | 추적 완료 | 누락 |
|---|---|---|---|
| 2026-10-05 | 7 | 5 | 6 |
| 2026-10-12 | 7 | 5 | 6 |
| 2026-10-19 | 7 | 5 | 6 |
| 2026-10-26 | 8 | 5 | 6 |
| 2026-11-02 | 9 | 6 | 5 |
| 2026-11-09 | 9 | 6 | 5 |
| 2026-11-16 | 9 | 6 | 5 |
| 2026-11-23 | 9 | 5 | 6 |
| 2026-11-30 | 9 | 5 | 6 |
| 2026-12-07 | 9 | 5 | 6 |
| 2026-12-14 | 9 | 6 | 5 |
