---
module: //tools/traceability
---

# 추적성 검사

## 요구사항

| ID | 내용 | ASIL | 상태 |
|---|---|---|---|
| SWR-TRC-001 | 코드와 테스트의 요구사항 태그를 모두 수집한다 | TCL | 승인 |
| SWR-TRC-002 | 없는 요구사항을 가리키는 태그를 오류로 보고한다 | TCL | 승인 |
| SWR-TRC-003 | 요구사항이 바뀌면 연결된 코드와 테스트를 알린다 | TCL | 승인 |
| SWR-TRC-004 | 검사 결과를 리뷰에 댓글로 남긴다 | QM | 승인 |

## 코드

| 위치 | 요구사항 |
|---|---|
| monorepo/tools/traceability/src/traceability_core.c:collect_tags | SWR-TRC-001@33dd07b0 |
| monorepo/tools/traceability/src/traceability_core.c:check_links | SWR-TRC-002@9a0187c2 |
| monorepo/tools/traceability/src/traceability_core.c:check_version | SWR-TRC-003@b8e1883e |
| monorepo/tools/traceability/src/traceability_output.c:post_review | SWR-TRC-004@ae0eda15 |

## 단위테스트

| 타깃 | 테스트 | 요구사항 |
|---|---|---|
| //tools/traceability:test_core | 태그 수집 | SWR-TRC-001@33dd07b0 |
| //tools/traceability:test_core | 링크 검사 | SWR-TRC-002@9a0187c2 |
| //tools/traceability:test_output | 리뷰 댓글 | SWR-TRC-004@ae0eda15 |

## 조치

| 대상 | 누락 | 처리 | 담당 | 기한 | 티켓 | 메모 |
|---|---|---|---|---|---|---|
| SWR-TRC-003 | 단위검증 누락 | 조치 중 | song.ej | 2026-12-29 | SWD-10993 |  |

## 이력

| 날짜 | 요구사항 | 추적 완료 | 누락 |
|---|---|---|---|
| 2026-10-05 | 3 | 1 | 4 |
| 2026-10-12 | 3 | 1 | 4 |
| 2026-10-19 | 3 | 2 | 3 |
| 2026-10-26 | 3 | 2 | 3 |
| 2026-11-02 | 3 | 3 | 2 |
| 2026-11-09 | 3 | 3 | 2 |
| 2026-11-16 | 3 | 3 | 2 |
| 2026-11-23 | 3 | 3 | 2 |
| 2026-11-30 | 3 | 3 | 2 |
| 2026-12-07 | 4 | 4 | 1 |
| 2026-12-14 | 4 | 4 | 1 |
