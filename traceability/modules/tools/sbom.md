---
module: //tools/sbom
---

# SBOM 생성

## 요구사항

| ID | 내용 | ASIL | 상태 |
|---|---|---|---|
| SWR-SBM-001 | 릴리스마다 CycloneDX 형식의 SBOM을 만든다 | QM | 승인 |
| SWR-SBM-002 | 라이선스를 알 수 없는 구성요소를 표시한다 | QM | 승인 |
| SWR-SBM-003 | 구성요소의 출처 주소와 해시를 기록한다 | QM | 승인 |

## 코드

| 위치 | 요구사항 |
|---|---|
| monorepo/tools/sbom/src/sbom_output.c:write_sbom | SWR-SBM-001@ab5a8a35 |
| monorepo/tools/sbom/src/sbom_core.c:flag_license | SWR-SBM-002@7a516948 |
| monorepo/tools/sbom/src/sbom_core.c:record_source | SWR-SBM-003@10e6cb08 |

## 단위테스트

| 타깃 | 테스트 | 요구사항 |
|---|---|---|
| //tools/sbom:test_output | SBOM 형식 | SWR-SBM-001@ab5a8a35 |
| //tools/sbom:test_core | 라이선스 표시 | SWR-SBM-002@7a516948 |
| //tools/sbom:test_core | 출처 기록 | SWR-SBM-003@10e6cb08 |

## 조치

등록된 조치가 없습니다.

## 이력

| 날짜 | 요구사항 | 추적 완료 | 누락 |
|---|---|---|---|
| 2026-10-05 | 3 | 1 | 2 |
| 2026-10-12 | 3 | 1 | 2 |
| 2026-10-19 | 3 | 1 | 2 |
| 2026-10-26 | 3 | 1 | 2 |
| 2026-11-02 | 3 | 1 | 2 |
| 2026-11-09 | 3 | 1 | 2 |
| 2026-11-16 | 3 | 1 | 2 |
| 2026-11-23 | 3 | 1 | 2 |
| 2026-11-30 | 3 | 1 | 2 |
| 2026-12-07 | 3 | 1 | 2 |
| 2026-12-14 | 3 | 2 | 1 |
