---
module: //ivi/media
measured: 2026-12-20
---

# 미디어 · 블루투스

## 정적분석

| 등급 | 규칙 | 내용 | 위치 | 상태 |
|---|---|---|---|---|
| Required | MISRA-C2012-17.7 | 함수 반환값을 사용하지 않음 | monorepo/ivi/media/src/media_core.c:575 | 신규 |
| Required | MISRA-C2012-8.4 | 외부 함수의 선언이 보이지 않음 | monorepo/ivi/media/src/media_diag.c:659 | 신규 |
| Required | MISRA-C2012-10.4 | 피연산자의 기본 타입이 서로 다름 | monorepo/ivi/media/src/media_output.c:278 | 기존 |
| Required | MISRA-C2012-8.4 | 외부 함수의 선언이 보이지 않음 | monorepo/ivi/media/src/media_diag.c:229 | 기존 |
| Required | MISRA-C2012-17.7 | 함수 반환값을 사용하지 않음 | monorepo/ivi/media/src/media_diag.c:749 | 기존 |
| Required | MISRA-C2012-8.4 | 외부 함수의 선언이 보이지 않음 | monorepo/ivi/media/src/media_input.c:847 | 기존 |
| Required | MISRA-C2012-8.4 | 외부 함수의 선언이 보이지 않음 | monorepo/ivi/media/src/media_diag.c:938 | 기존 |
| Required | MISRA-C2012-17.7 | 함수 반환값을 사용하지 않음 | monorepo/ivi/media/src/media_output.c:190 | 기존 |
| Required | MISRA-C2012-8.4 | 외부 함수의 선언이 보이지 않음 | monorepo/ivi/media/src/media_output.c:68 | 기존 |
| Required | MISRA-C2012-21.6 | 표준 입출력 함수 사용 | monorepo/ivi/media/src/media_output.c:911 | 기존 |
| Required | MISRA-C2012-10.3 | 더 좁은 타입으로 암묵적 대입 | monorepo/ivi/media/src/media_diag.c:562 | 기존 |
| Required | MISRA-C2012-8.4 | 외부 함수의 선언이 보이지 않음 | monorepo/ivi/media/src/media_diag.c:226 | 기존 |
| Required | MISRA-C2012-17.7 | 함수 반환값을 사용하지 않음 | monorepo/ivi/media/src/media_input.c:829 | 기존 |
| Required | MISRA-C2012-21.6 | 표준 입출력 함수 사용 | monorepo/ivi/media/src/media_config.c:916 | 기존 |
| Required | MISRA-C2012-14.3 | 항상 참 또는 거짓인 조건식 | monorepo/ivi/media/src/media_config.c:809 | 기존 |
| Required | MISRA-C2012-10.4 | 피연산자의 기본 타입이 서로 다름 | monorepo/ivi/media/src/media_diag.c:179 | 기존 |
| Required | MISRA-C2012-10.3 | 더 좁은 타입으로 암묵적 대입 | monorepo/ivi/media/src/media_config.c:671 | 기존 |
| Required | MISRA-C2012-14.3 | 항상 참 또는 거짓인 조건식 | monorepo/ivi/media/src/media_input.c:923 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/ivi/media/src/media_output.c:943 | 기존 |
| Advisory | MISRA-C2012-8.9 | 한 함수에서만 쓰는 객체가 파일 범위에 있음 | monorepo/ivi/media/src/media_diag.c:123 | 기존 |
| Advisory | MISRA-C2012-12.1 | 연산자 우선순위가 괄호로 드러나지 않음 | monorepo/ivi/media/src/media_core.c:105 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/ivi/media/src/media_output.c:69 | 기존 |
| Advisory | MISRA-C2012-12.1 | 연산자 우선순위가 괄호로 드러나지 않음 | monorepo/ivi/media/src/media_config.c:734 | 기존 |
| Advisory | MISRA-C2012-12.1 | 연산자 우선순위가 괄호로 드러나지 않음 | monorepo/ivi/media/src/media_output.c:765 | 기존 |
| Advisory | MISRA-C2012-8.9 | 한 함수에서만 쓰는 객체가 파일 범위에 있음 | monorepo/ivi/media/src/media_core.c:480 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/ivi/media/src/media_config.c:660 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/ivi/media/src/media_input.c:962 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/ivi/media/src/media_input.c:958 | 기존 |
| Advisory | MISRA-C2012-12.1 | 연산자 우선순위가 괄호로 드러나지 않음 | monorepo/ivi/media/src/media_config.c:656 | 기존 |
| Advisory | MISRA-C2012-2.7 | 사용하지 않는 매개변수 | monorepo/ivi/media/src/media_core.c:972 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/ivi/media/src/media_config.c:222 | 기존 |
| Advisory | MISRA-C2012-11.5 | void 포인터를 객체 포인터로 변환 | monorepo/ivi/media/src/media_config.c:314 | 기존 |
| Advisory | MISRA-C2012-8.9 | 한 함수에서만 쓰는 객체가 파일 범위에 있음 | monorepo/ivi/media/src/media_diag.c:127 | 기존 |
| Advisory | MISRA-C2012-8.9 | 한 함수에서만 쓰는 객체가 파일 범위에 있음 | monorepo/ivi/media/src/media_config.c:657 | 기존 |
| Advisory | MISRA-C2012-8.9 | 한 함수에서만 쓰는 객체가 파일 범위에 있음 | monorepo/ivi/media/src/media_output.c:814 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/ivi/media/src/media_diag.c:441 | 기존 |
| Advisory | MISRA-C2012-8.9 | 한 함수에서만 쓰는 객체가 파일 범위에 있음 | monorepo/ivi/media/src/media_input.c:81 | 기존 |
| Advisory | MISRA-C2012-11.5 | void 포인터를 객체 포인터로 변환 | monorepo/ivi/media/src/media_input.c:371 | 기존 |
| Advisory | MISRA-C2012-8.9 | 한 함수에서만 쓰는 객체가 파일 범위에 있음 | monorepo/ivi/media/src/media_core.c:780 | 기존 |
| Advisory | MISRA-C2012-8.9 | 한 함수에서만 쓰는 객체가 파일 범위에 있음 | monorepo/ivi/media/src/media_output.c:899 | 기존 |
| Advisory | MISRA-C2012-12.1 | 연산자 우선순위가 괄호로 드러나지 않음 | monorepo/ivi/media/src/media_core.c:761 | 기존 |
| Advisory | MISRA-C2012-8.9 | 한 함수에서만 쓰는 객체가 파일 범위에 있음 | monorepo/ivi/media/src/media_core.c:686 | 기존 |
| Advisory | MISRA-C2012-8.9 | 한 함수에서만 쓰는 객체가 파일 범위에 있음 | monorepo/ivi/media/src/media_core.c:954 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/ivi/media/src/media_config.c:278 | 기존 |
| Advisory | MISRA-C2012-8.9 | 한 함수에서만 쓰는 객체가 파일 범위에 있음 | monorepo/ivi/media/src/media_core.c:574 | 기존 |
| Advisory | MISRA-C2012-12.1 | 연산자 우선순위가 괄호로 드러나지 않음 | monorepo/ivi/media/src/media_diag.c:88 | 기존 |
| Advisory | MISRA-C2012-12.1 | 연산자 우선순위가 괄호로 드러나지 않음 | monorepo/ivi/media/src/media_input.c:140 | 기존 |
| Advisory | MISRA-C2012-8.9 | 한 함수에서만 쓰는 객체가 파일 범위에 있음 | monorepo/ivi/media/src/media_input.c:121 | 기존 |
| Advisory | MISRA-C2012-8.9 | 한 함수에서만 쓰는 객체가 파일 범위에 있음 | monorepo/ivi/media/src/media_core.c:743 | 기존 |

## 단위테스트

| 전체 | 건너뜀 | 시간(초) |
|---|---|---|
| 139 | 6 | 65.3 |

## 실패한 테스트

실패가 없습니다.

## 커버리지

| 파일 | 구문 | 분기 | MC/DC |
|---|---|---|---|
| monorepo/ivi/media/src/media_core.c | 529/805 | 179/338 | - |
| monorepo/ivi/media/src/media_input.c | 317/521 | 105/219 | - |
| monorepo/ivi/media/src/media_output.c | 303/474 | 102/199 | - |
| monorepo/ivi/media/src/media_config.c | 192/332 | 63/139 | - |
| monorepo/ivi/media/src/media_diag.c | 140/237 | 46/100 | - |

## 이력

| 날짜 | Mandatory | Required | Advisory | 신규 | deviation 승인 | deviation 검토 중 | 테스트 | 실패 | 건너뜀 | 시간(초) | 구문 | 분기 | MC/DC |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-23 | 0 | 12 | 37 | 0 | 0 | 0 | 122 | 0 | 6 | 58.8 | 1485/2369 | 500/995 | - |
| 2026-11-24 | 0 | 12 | 37 | 0 | 0 | 0 | 123 | 0 | 6 | 59.0 | 1494/2369 | 498/995 | - |
| 2026-11-25 | 0 | 13 | 37 | 1 | 0 | 0 | 124 | 0 | 6 | 59.3 | 1502/2369 | 500/995 | - |
| 2026-11-26 | 0 | 13 | 37 | 0 | 0 | 0 | 124 | 0 | 6 | 59.5 | 1491/2369 | 503/995 | - |
| 2026-11-27 | 0 | 12 | 37 | 0 | 0 | 0 | 125 | 0 | 6 | 59.7 | 1484/2369 | 496/995 | - |
| 2026-11-28 | 0 | 14 | 35 | 2 | 0 | 0 | 125 | 0 | 6 | 60.0 | 1496/2369 | 497/995 | - |
| 2026-11-29 | 0 | 15 | 35 | 1 | 0 | 0 | 126 | 0 | 6 | 60.2 | 1497/2369 | 500/995 | - |
| 2026-11-30 | 0 | 14 | 35 | 0 | 0 | 0 | 127 | 0 | 6 | 60.5 | 1494/2369 | 497/995 | - |
| 2026-12-01 | 0 | 15 | 35 | 1 | 0 | 0 | 127 | 0 | 6 | 60.7 | 1494/2369 | 499/995 | - |
| 2026-12-02 | 0 | 13 | 35 | 0 | 0 | 0 | 128 | 0 | 6 | 61.0 | 1490/2369 | 498/995 | - |
| 2026-12-03 | 0 | 14 | 35 | 1 | 0 | 0 | 128 | 0 | 6 | 61.2 | 1486/2369 | 496/995 | - |
| 2026-12-04 | 0 | 15 | 35 | 1 | 0 | 0 | 129 | 0 | 6 | 61.4 | 1487/2369 | 495/995 | - |
| 2026-12-05 | 0 | 15 | 35 | 0 | 0 | 0 | 130 | 0 | 6 | 61.7 | 1490/2369 | 497/995 | - |
| 2026-12-06 | 0 | 14 | 34 | 0 | 0 | 0 | 130 | 0 | 6 | 61.9 | 1489/2369 | 499/995 | - |
| 2026-12-07 | 0 | 15 | 34 | 1 | 0 | 0 | 131 | 0 | 6 | 62.2 | 1483/2369 | 498/995 | - |
| 2026-12-08 | 0 | 14 | 34 | 0 | 0 | 0 | 132 | 0 | 6 | 62.4 | 1490/2369 | 498/995 | - |
| 2026-12-09 | 0 | 14 | 34 | 0 | 0 | 0 | 132 | 0 | 6 | 62.7 | 1487/2369 | 498/995 | - |
| 2026-12-10 | 0 | 15 | 33 | 1 | 0 | 0 | 133 | 0 | 6 | 62.9 | 1481/2369 | 496/995 | - |
| 2026-12-11 | 0 | 15 | 33 | 0 | 0 | 0 | 133 | 0 | 6 | 63.1 | 1488/2369 | 497/995 | - |
| 2026-12-12 | 0 | 15 | 33 | 0 | 0 | 0 | 134 | 0 | 6 | 63.4 | 1483/2369 | 495/995 | - |
| 2026-12-13 | 0 | 15 | 33 | 0 | 0 | 0 | 135 | 0 | 6 | 63.6 | 1481/2369 | 495/995 | - |
| 2026-12-14 | 0 | 15 | 32 | 0 | 0 | 0 | 135 | 0 | 6 | 63.9 | 1483/2369 | 497/995 | - |
| 2026-12-15 | 0 | 15 | 32 | 0 | 0 | 0 | 136 | 0 | 6 | 64.1 | 1485/2369 | 496/995 | - |
| 2026-12-16 | 0 | 16 | 32 | 1 | 0 | 0 | 137 | 0 | 6 | 64.3 | 1481/2369 | 495/995 | - |
| 2026-12-17 | 0 | 16 | 32 | 0 | 0 | 0 | 137 | 0 | 6 | 64.6 | 1481/2369 | 495/995 | - |
| 2026-12-18 | 0 | 16 | 31 | 0 | 0 | 0 | 138 | 0 | 6 | 64.8 | 1482/2369 | 494/995 | - |
| 2026-12-19 | 0 | 16 | 31 | 0 | 0 | 0 | 138 | 1 | 6 | 65.1 | 1481/2369 | 495/995 | - |
| 2026-12-20 | 0 | 18 | 31 | 2 | 0 | 0 | 139 | 0 | 6 | 65.3 | 1481/2369 | 495/995 | - |
