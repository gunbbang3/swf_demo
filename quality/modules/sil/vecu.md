---
module: //sil/vecu
measured: 2026-12-20
---

# vECU SIL 환경

## 정적분석

| 등급 | 규칙 | 내용 | 위치 | 상태 |
|---|---|---|---|---|
| Required | MISRA-C2012-14.3 | 항상 참 또는 거짓인 조건식 | monorepo/sil/vecu/src/vecu_config.c:866 | 기존 |
| Required | MISRA-C2012-10.3 | 더 좁은 타입으로 암묵적 대입 | monorepo/sil/vecu/src/vecu_core.c:502 | 기존 |
| Required | MISRA-C2012-8.4 | 외부 함수의 선언이 보이지 않음 | monorepo/sil/vecu/src/vecu_core.c:439 | 기존 |
| Required | MISRA-C2012-21.6 | 표준 입출력 함수 사용 | monorepo/sil/vecu/src/vecu_output.c:748 | 기존 |
| Required | MISRA-C2012-17.7 | 함수 반환값을 사용하지 않음 | monorepo/sil/vecu/src/vecu_core.c:254 | 기존 |
| Required | MISRA-C2012-8.4 | 외부 함수의 선언이 보이지 않음 | monorepo/sil/vecu/src/vecu_diag.c:908 | 기존 |
| Required | MISRA-C2012-8.4 | 외부 함수의 선언이 보이지 않음 | monorepo/sil/vecu/src/vecu_core.c:930 | 기존 |
| Required | MISRA-C2012-8.4 | 외부 함수의 선언이 보이지 않음 | monorepo/sil/vecu/src/vecu_output.c:312 | 기존 |
| Required | MISRA-C2012-10.4 | 피연산자의 기본 타입이 서로 다름 | monorepo/sil/vecu/src/vecu_core.c:679 | 기존 |
| Required | MISRA-C2012-10.4 | 피연산자의 기본 타입이 서로 다름 | monorepo/sil/vecu/src/vecu_diag.c:259 | 기존 |
| Advisory | MISRA-C2012-8.9 | 한 함수에서만 쓰는 객체가 파일 범위에 있음 | monorepo/sil/vecu/src/vecu_output.c:219 | 기존 |
| Advisory | MISRA-C2012-8.9 | 한 함수에서만 쓰는 객체가 파일 범위에 있음 | monorepo/sil/vecu/src/vecu_config.c:411 | 기존 |
| Advisory | MISRA-C2012-12.1 | 연산자 우선순위가 괄호로 드러나지 않음 | monorepo/sil/vecu/src/vecu_diag.c:824 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/sil/vecu/src/vecu_config.c:255 | 기존 |
| Advisory | MISRA-C2012-12.1 | 연산자 우선순위가 괄호로 드러나지 않음 | monorepo/sil/vecu/src/vecu_diag.c:451 | 기존 |
| Advisory | MISRA-C2012-8.9 | 한 함수에서만 쓰는 객체가 파일 범위에 있음 | monorepo/sil/vecu/src/vecu_core.c:150 | 기존 |
| Advisory | MISRA-C2012-11.5 | void 포인터를 객체 포인터로 변환 | monorepo/sil/vecu/src/vecu_core.c:86 | 기존 |
| Advisory | MISRA-C2012-11.5 | void 포인터를 객체 포인터로 변환 | monorepo/sil/vecu/src/vecu_core.c:96 | 기존 |
| Advisory | MISRA-C2012-8.9 | 한 함수에서만 쓰는 객체가 파일 범위에 있음 | monorepo/sil/vecu/src/vecu_input.c:339 | 기존 |
| Advisory | MISRA-C2012-8.9 | 한 함수에서만 쓰는 객체가 파일 범위에 있음 | monorepo/sil/vecu/src/vecu_diag.c:834 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/sil/vecu/src/vecu_output.c:46 | 기존 |
| Advisory | MISRA-C2012-8.9 | 한 함수에서만 쓰는 객체가 파일 범위에 있음 | monorepo/sil/vecu/src/vecu_input.c:107 | 기존 |
| Advisory | MISRA-C2012-11.5 | void 포인터를 객체 포인터로 변환 | monorepo/sil/vecu/src/vecu_input.c:441 | 기존 |
| Advisory | MISRA-C2012-12.1 | 연산자 우선순위가 괄호로 드러나지 않음 | monorepo/sil/vecu/src/vecu_core.c:743 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/sil/vecu/src/vecu_config.c:34 | 기존 |
| Advisory | MISRA-C2012-8.9 | 한 함수에서만 쓰는 객체가 파일 범위에 있음 | monorepo/sil/vecu/src/vecu_config.c:303 | 기존 |
| Advisory | MISRA-C2012-8.9 | 한 함수에서만 쓰는 객체가 파일 범위에 있음 | monorepo/sil/vecu/src/vecu_input.c:910 | 기존 |
| Advisory | MISRA-C2012-2.7 | 사용하지 않는 매개변수 | monorepo/sil/vecu/src/vecu_config.c:204 | 기존 |

## 단위테스트

| 전체 | 건너뜀 | 시간(초) |
|---|---|---|
| 126 | 2 | 58.3 |

## 실패한 테스트

실패가 없습니다.

## 커버리지

| 파일 | 구문 | 분기 | MC/DC |
|---|---|---|---|
| monorepo/sil/vecu/src/vecu_core.c | 564/807 | 195/339 | - |
| monorepo/sil/vecu/src/vecu_input.c | 340/522 | 115/219 | - |
| monorepo/sil/vecu/src/vecu_output.c | 323/475 | 110/199 | - |
| monorepo/sil/vecu/src/vecu_config.c | 206/332 | 69/140 | - |
| monorepo/sil/vecu/src/vecu_diag.c | 150/237 | 50/100 | - |

## 이력

| 날짜 | Mandatory | Required | Advisory | 신규 | deviation 승인 | deviation 검토 중 | 테스트 | 실패 | 건너뜀 | 시간(초) | 구문 | 분기 | MC/DC |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-23 | 0 | 15 | 22 | 0 | 0 | 0 | 111 | 0 | 2 | 52.5 | 1415/2373 | 466/997 | - |
| 2026-11-24 | 0 | 15 | 22 | 0 | 0 | 0 | 111 | 0 | 2 | 52.7 | 1424/2373 | 472/997 | - |
| 2026-11-25 | 0 | 16 | 21 | 1 | 0 | 0 | 112 | 0 | 2 | 52.9 | 1443/2373 | 471/997 | - |
| 2026-11-26 | 0 | 15 | 21 | 0 | 0 | 0 | 113 | 0 | 2 | 53.1 | 1434/2373 | 475/997 | - |
| 2026-11-27 | 0 | 16 | 22 | 1 | 0 | 0 | 113 | 0 | 2 | 53.3 | 1443/2373 | 472/997 | - |
| 2026-11-28 | 0 | 14 | 21 | 0 | 0 | 0 | 114 | 0 | 2 | 53.5 | 1459/2373 | 481/997 | - |
| 2026-11-29 | 0 | 14 | 21 | 0 | 0 | 0 | 114 | 0 | 2 | 53.8 | 1457/2373 | 484/997 | - |
| 2026-11-30 | 0 | 14 | 21 | 0 | 0 | 0 | 115 | 0 | 2 | 54.0 | 1470/2373 | 484/997 | - |
| 2026-12-01 | 0 | 14 | 20 | 0 | 0 | 0 | 115 | 0 | 2 | 54.2 | 1463/2373 | 485/997 | - |
| 2026-12-02 | 0 | 13 | 21 | 0 | 0 | 0 | 116 | 0 | 2 | 54.4 | 1469/2373 | 488/997 | - |
| 2026-12-03 | 0 | 14 | 20 | 1 | 0 | 0 | 116 | 0 | 2 | 54.6 | 1490/2373 | 494/997 | - |
| 2026-12-04 | 0 | 13 | 20 | 0 | 0 | 0 | 117 | 0 | 2 | 54.8 | 1484/2373 | 499/997 | - |
| 2026-12-05 | 0 | 13 | 19 | 0 | 0 | 0 | 118 | 0 | 2 | 55.1 | 1498/2373 | 497/997 | - |
| 2026-12-06 | 0 | 14 | 20 | 1 | 0 | 0 | 118 | 0 | 2 | 55.3 | 1505/2373 | 503/997 | - |
| 2026-12-07 | 0 | 13 | 20 | 0 | 0 | 0 | 119 | 0 | 2 | 55.5 | 1507/2373 | 506/997 | - |
| 2026-12-08 | 0 | 13 | 20 | 0 | 0 | 0 | 119 | 0 | 2 | 55.7 | 1517/2373 | 509/997 | - |
| 2026-12-09 | 0 | 13 | 19 | 0 | 0 | 0 | 120 | 0 | 2 | 55.9 | 1521/2373 | 507/997 | - |
| 2026-12-10 | 0 | 13 | 19 | 0 | 0 | 0 | 120 | 0 | 2 | 56.1 | 1520/2373 | 511/997 | - |
| 2026-12-11 | 0 | 12 | 19 | 0 | 0 | 0 | 121 | 0 | 2 | 56.4 | 1531/2373 | 515/997 | - |
| 2026-12-12 | 0 | 12 | 19 | 0 | 0 | 0 | 122 | 0 | 2 | 56.6 | 1533/2373 | 518/997 | - |
| 2026-12-13 | 0 | 12 | 19 | 0 | 0 | 0 | 122 | 0 | 2 | 56.8 | 1541/2373 | 521/997 | - |
| 2026-12-14 | 0 | 11 | 19 | 0 | 0 | 0 | 123 | 0 | 2 | 57.0 | 1550/2373 | 524/997 | - |
| 2026-12-15 | 0 | 11 | 19 | 0 | 0 | 0 | 123 | 0 | 2 | 57.2 | 1555/2373 | 525/997 | - |
| 2026-12-16 | 0 | 11 | 18 | 0 | 0 | 0 | 124 | 0 | 2 | 57.4 | 1558/2373 | 528/997 | - |
| 2026-12-17 | 0 | 11 | 18 | 0 | 0 | 0 | 124 | 0 | 2 | 57.7 | 1565/2373 | 531/997 | - |
| 2026-12-18 | 0 | 10 | 18 | 0 | 0 | 0 | 125 | 0 | 2 | 57.9 | 1571/2373 | 534/997 | - |
| 2026-12-19 | 0 | 10 | 18 | 0 | 0 | 0 | 125 | 0 | 2 | 58.1 | 1577/2373 | 537/997 | - |
| 2026-12-20 | 0 | 10 | 18 | 0 | 0 | 0 | 126 | 0 | 2 | 58.3 | 1583/2373 | 539/997 | - |
