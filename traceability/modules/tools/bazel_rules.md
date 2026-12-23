---
module: //tools/bazel_rules
---

# Bazel 규칙 · 툴체인

## 요구사항

| ID | 내용 | ASIL | 상태 |
|---|---|---|---|
| SWR-BZL-001 | 같은 입력으로 빌드하면 같은 바이너리를 만든다 | TCL | 승인 |
| SWR-BZL-002 | 허용하지 않은 컴파일러 옵션이 있으면 빌드를 멈춘다 | TCL | 승인 |
| SWR-BZL-003 | ASIL 태그가 없는 타깃을 찾아 알린다 | TCL | 승인 |
| SWR-BZL-004 | 원격 캐시가 응답하지 않으면 로컬에서 빌드한다 | TCL | 승인 |

## 코드

| 위치 | 요구사항 |
|---|---|
| monorepo/tools/bazel_rules/src/bazel_rules_core.c:register_toolchain | SWR-BZL-001@cab4934f |
| monorepo/tools/bazel_rules/src/bazel_rules_config.c:check_copts | SWR-BZL-002@14815db2 |
| monorepo/tools/bazel_rules/src/bazel_rules_diag.c:check_tags | SWR-BZL-003@6c1fc29c |
| monorepo/tools/bazel_rules/src/bazel_rules_core.c:fallback_cache | SWR-BZL-004@a11fa532 |

## 단위테스트

| 타깃 | 테스트 | 요구사항 |
|---|---|---|
| //tools/bazel_rules:test_core | 재현 빌드 | SWR-BZL-001@cab4934f |
| //tools/bazel_rules:test_config | 옵션 검사 | SWR-BZL-002@14815db2 |
| //tools/bazel_rules:test_diag | 태그 검사 | SWR-BZL-003@6c1fc29c |

## 조치

등록된 조치가 없습니다.

## 이력

| 날짜 | 요구사항 | 추적 완료 | 누락 |
|---|---|---|---|
| 2026-10-05 | 4 | 2 | 2 |
| 2026-10-12 | 4 | 2 | 2 |
| 2026-10-19 | 4 | 2 | 2 |
| 2026-10-26 | 4 | 2 | 2 |
| 2026-11-02 | 4 | 2 | 2 |
| 2026-11-09 | 4 | 2 | 2 |
| 2026-11-16 | 4 | 2 | 2 |
| 2026-11-23 | 4 | 2 | 2 |
| 2026-11-30 | 4 | 3 | 1 |
| 2026-12-07 | 4 | 4 | 0 |
| 2026-12-14 | 4 | 3 | 1 |
