---
module: //ivi/navigation
measured: 2026-12-20
---

# 내비게이션

## 정적분석

| 등급 | 규칙 | 내용 | 위치 | 상태 |
|---|---|---|---|---|
| Required | MISRA-C2012-10.4 | 피연산자의 기본 타입이 서로 다름 | monorepo/ivi/navigation/src/navigation_output.c:549 | 기존 |
| Required | MISRA-C2012-8.4 | 외부 함수의 선언이 보이지 않음 | monorepo/ivi/navigation/src/navigation_core.c:380 | 기존 |
| Required | MISRA-C2012-8.4 | 외부 함수의 선언이 보이지 않음 | monorepo/ivi/navigation/src/navigation_core.c:850 | 기존 |
| Required | MISRA-C2012-8.4 | 외부 함수의 선언이 보이지 않음 | monorepo/ivi/navigation/src/navigation_config.c:958 | 기존 |
| Required | MISRA-C2012-14.3 | 항상 참 또는 거짓인 조건식 | monorepo/ivi/navigation/src/navigation_output.c:435 | 기존 |
| Required | MISRA-C2012-14.3 | 항상 참 또는 거짓인 조건식 | monorepo/ivi/navigation/src/navigation_config.c:55 | 기존 |
| Required | MISRA-C2012-10.3 | 더 좁은 타입으로 암묵적 대입 | monorepo/ivi/navigation/src/navigation_output.c:253 | 기존 |
| Required | MISRA-C2012-10.3 | 더 좁은 타입으로 암묵적 대입 | monorepo/ivi/navigation/src/navigation_input.c:590 | 기존 |
| Required | MISRA-C2012-17.7 | 함수 반환값을 사용하지 않음 | monorepo/ivi/navigation/src/navigation_diag.c:223 | 기존 |
| Required | MISRA-C2012-8.4 | 외부 함수의 선언이 보이지 않음 | monorepo/ivi/navigation/src/navigation_output.c:737 | 기존 |
| Required | MISRA-C2012-17.7 | 함수 반환값을 사용하지 않음 | monorepo/ivi/navigation/src/navigation_output.c:834 | 기존 |
| Required | MISRA-C2012-21.6 | 표준 입출력 함수 사용 | monorepo/ivi/navigation/src/navigation_diag.c:495 | 기존 |
| Required | MISRA-C2012-10.4 | 피연산자의 기본 타입이 서로 다름 | monorepo/ivi/navigation/src/navigation_core.c:763 | 기존 |
| Required | MISRA-C2012-10.4 | 피연산자의 기본 타입이 서로 다름 | monorepo/ivi/navigation/src/navigation_diag.c:206 | 기존 |
| Required | MISRA-C2012-17.7 | 함수 반환값을 사용하지 않음 | monorepo/ivi/navigation/src/navigation_core.c:331 | deviation 승인 |
| Required | MISRA-C2012-17.7 | 함수 반환값을 사용하지 않음 | monorepo/ivi/navigation/src/navigation_output.c:287 | deviation 승인 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/ivi/navigation/src/navigation_core.c:189 | 기존 |
| Advisory | MISRA-C2012-11.5 | void 포인터를 객체 포인터로 변환 | monorepo/ivi/navigation/src/navigation_config.c:158 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/ivi/navigation/src/navigation_config.c:646 | 기존 |
| Advisory | MISRA-C2012-8.9 | 한 함수에서만 쓰는 객체가 파일 범위에 있음 | monorepo/ivi/navigation/src/navigation_diag.c:848 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/ivi/navigation/src/navigation_config.c:674 | 기존 |
| Advisory | MISRA-C2012-8.9 | 한 함수에서만 쓰는 객체가 파일 범위에 있음 | monorepo/ivi/navigation/src/navigation_output.c:937 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/ivi/navigation/src/navigation_config.c:291 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/ivi/navigation/src/navigation_diag.c:783 | 기존 |
| Advisory | MISRA-C2012-12.1 | 연산자 우선순위가 괄호로 드러나지 않음 | monorepo/ivi/navigation/src/navigation_input.c:295 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/ivi/navigation/src/navigation_input.c:302 | 기존 |
| Advisory | MISRA-C2012-11.5 | void 포인터를 객체 포인터로 변환 | monorepo/ivi/navigation/src/navigation_input.c:514 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/ivi/navigation/src/navigation_config.c:46 | 기존 |
| Advisory | MISRA-C2012-8.9 | 한 함수에서만 쓰는 객체가 파일 범위에 있음 | monorepo/ivi/navigation/src/navigation_core.c:744 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/ivi/navigation/src/navigation_diag.c:671 | 기존 |
| Advisory | MISRA-C2012-12.1 | 연산자 우선순위가 괄호로 드러나지 않음 | monorepo/ivi/navigation/src/navigation_config.c:196 | 기존 |
| Advisory | MISRA-C2012-8.9 | 한 함수에서만 쓰는 객체가 파일 범위에 있음 | monorepo/ivi/navigation/src/navigation_output.c:396 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/ivi/navigation/src/navigation_diag.c:684 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/ivi/navigation/src/navigation_config.c:380 | 기존 |
| Advisory | MISRA-C2012-2.7 | 사용하지 않는 매개변수 | monorepo/ivi/navigation/src/navigation_input.c:891 | 기존 |
| Advisory | MISRA-C2012-2.7 | 사용하지 않는 매개변수 | monorepo/ivi/navigation/src/navigation_diag.c:348 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/ivi/navigation/src/navigation_config.c:804 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/ivi/navigation/src/navigation_diag.c:166 | 기존 |
| Advisory | MISRA-C2012-2.7 | 사용하지 않는 매개변수 | monorepo/ivi/navigation/src/navigation_input.c:219 | 기존 |
| Advisory | MISRA-C2012-11.5 | void 포인터를 객체 포인터로 변환 | monorepo/ivi/navigation/src/navigation_config.c:519 | 기존 |
| Advisory | MISRA-C2012-8.9 | 한 함수에서만 쓰는 객체가 파일 범위에 있음 | monorepo/ivi/navigation/src/navigation_config.c:949 | 기존 |
| Advisory | MISRA-C2012-2.7 | 사용하지 않는 매개변수 | monorepo/ivi/navigation/src/navigation_diag.c:328 | 기존 |
| Advisory | MISRA-C2012-12.1 | 연산자 우선순위가 괄호로 드러나지 않음 | monorepo/ivi/navigation/src/navigation_output.c:504 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/ivi/navigation/src/navigation_diag.c:781 | 기존 |
| Advisory | MISRA-C2012-2.7 | 사용하지 않는 매개변수 | monorepo/ivi/navigation/src/navigation_diag.c:882 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/ivi/navigation/src/navigation_output.c:787 | 기존 |
| Advisory | MISRA-C2012-11.5 | void 포인터를 객체 포인터로 변환 | monorepo/ivi/navigation/src/navigation_core.c:68 | 기존 |
| Advisory | MISRA-C2012-8.9 | 한 함수에서만 쓰는 객체가 파일 범위에 있음 | monorepo/ivi/navigation/src/navigation_config.c:720 | 기존 |
| Advisory | MISRA-C2012-11.5 | void 포인터를 객체 포인터로 변환 | monorepo/ivi/navigation/src/navigation_diag.c:46 | 기존 |
| Advisory | MISRA-C2012-2.7 | 사용하지 않는 매개변수 | monorepo/ivi/navigation/src/navigation_diag.c:102 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/ivi/navigation/src/navigation_config.c:438 | 기존 |
| Advisory | MISRA-C2012-8.9 | 한 함수에서만 쓰는 객체가 파일 범위에 있음 | monorepo/ivi/navigation/src/navigation_input.c:964 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/ivi/navigation/src/navigation_input.c:243 | 기존 |
| Advisory | MISRA-C2012-8.9 | 한 함수에서만 쓰는 객체가 파일 범위에 있음 | monorepo/ivi/navigation/src/navigation_core.c:962 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/ivi/navigation/src/navigation_diag.c:940 | 기존 |
| Advisory | MISRA-C2012-11.5 | void 포인터를 객체 포인터로 변환 | monorepo/ivi/navigation/src/navigation_diag.c:108 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/ivi/navigation/src/navigation_diag.c:560 | 기존 |
| Advisory | MISRA-C2012-8.9 | 한 함수에서만 쓰는 객체가 파일 범위에 있음 | monorepo/ivi/navigation/src/navigation_diag.c:929 | 기존 |

## 단위테스트

| 전체 | 건너뜀 | 시간(초) |
|---|---|---|
| 440 | 4 | 207.0 |

## 실패한 테스트

실패가 없습니다.

## 커버리지

| 파일 | 구문 | 분기 | MC/DC |
|---|---|---|---|
| monorepo/ivi/navigation/src/navigation_core.c | 1848/2375 | 664/998 | - |
| monorepo/ivi/navigation/src/navigation_input.c | 1121/1537 | 397/645 | - |
| monorepo/ivi/navigation/src/navigation_output.c | 1060/1397 | 379/587 | - |
| monorepo/ivi/navigation/src/navigation_config.c | 685/978 | 242/411 | - |
| monorepo/ivi/navigation/src/navigation_diag.c | 497/698 | 175/293 | - |

## 이력

| 날짜 | Mandatory | Required | Advisory | 신규 | deviation 승인 | deviation 검토 중 | 테스트 | 실패 | 건너뜀 | 시간(초) | 구문 | 분기 | MC/DC |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-23 | 0 | 22 | 50 | 0 | 2 | 0 | 387 | 0 | 4 | 186.4 | 4821/6985 | 1677/2934 | - |
| 2026-11-24 | 0 | 21 | 50 | 0 | 2 | 0 | 389 | 0 | 4 | 187.2 | 4834/6985 | 1688/2934 | - |
| 2026-11-25 | 0 | 19 | 49 | 0 | 2 | 0 | 391 | 0 | 4 | 187.9 | 4880/6985 | 1689/2934 | - |
| 2026-11-26 | 0 | 19 | 49 | 0 | 2 | 0 | 393 | 1 | 4 | 188.7 | 4883/6985 | 1683/2934 | - |
| 2026-11-27 | 0 | 20 | 49 | 1 | 2 | 0 | 395 | 0 | 4 | 189.5 | 4858/6985 | 1689/2934 | - |
| 2026-11-28 | 0 | 19 | 48 | 0 | 2 | 0 | 397 | 0 | 4 | 190.2 | 4870/6985 | 1700/2934 | - |
| 2026-11-29 | 0 | 20 | 49 | 1 | 2 | 0 | 399 | 0 | 4 | 191.0 | 4907/6985 | 1704/2934 | - |
| 2026-11-30 | 0 | 18 | 48 | 0 | 2 | 0 | 401 | 0 | 4 | 191.8 | 4944/6985 | 1720/2934 | - |
| 2026-12-01 | 0 | 18 | 48 | 0 | 2 | 0 | 403 | 0 | 4 | 192.5 | 4917/6985 | 1741/2934 | - |
| 2026-12-02 | 0 | 19 | 48 | 1 | 2 | 0 | 405 | 0 | 4 | 193.3 | 4939/6985 | 1740/2934 | - |
| 2026-12-03 | 0 | 18 | 47 | 0 | 2 | 0 | 407 | 0 | 4 | 194.1 | 4947/6985 | 1743/2934 | - |
| 2026-12-04 | 0 | 19 | 48 | 1 | 2 | 0 | 409 | 0 | 4 | 194.8 | 4965/6985 | 1759/2934 | - |
| 2026-12-05 | 0 | 18 | 47 | 0 | 2 | 0 | 411 | 0 | 4 | 195.6 | 4977/6985 | 1754/2934 | - |
| 2026-12-06 | 0 | 18 | 46 | 0 | 2 | 0 | 413 | 0 | 4 | 196.4 | 5005/6985 | 1769/2934 | - |
| 2026-12-07 | 0 | 18 | 46 | 0 | 2 | 0 | 415 | 0 | 4 | 197.2 | 5028/6985 | 1767/2934 | - |
| 2026-12-08 | 0 | 17 | 46 | 0 | 2 | 0 | 417 | 0 | 4 | 197.9 | 5042/6985 | 1774/2934 | - |
| 2026-12-09 | 0 | 17 | 45 | 0 | 2 | 0 | 418 | 0 | 4 | 198.7 | 5052/6985 | 1779/2934 | - |
| 2026-12-10 | 0 | 16 | 45 | 0 | 2 | 0 | 420 | 0 | 4 | 199.5 | 5078/6985 | 1793/2934 | - |
| 2026-12-11 | 0 | 16 | 45 | 0 | 2 | 0 | 422 | 0 | 4 | 200.2 | 5082/6985 | 1799/2934 | - |
| 2026-12-12 | 0 | 16 | 45 | 0 | 2 | 0 | 424 | 0 | 4 | 201.0 | 5101/6985 | 1802/2934 | - |
| 2026-12-13 | 0 | 16 | 44 | 0 | 2 | 0 | 426 | 0 | 4 | 201.8 | 5103/6985 | 1808/2934 | - |
| 2026-12-14 | 0 | 16 | 44 | 0 | 2 | 0 | 428 | 0 | 4 | 202.5 | 5120/6985 | 1820/2934 | - |
| 2026-12-15 | 0 | 15 | 44 | 0 | 2 | 0 | 430 | 0 | 4 | 203.3 | 5143/6985 | 1825/2934 | - |
| 2026-12-16 | 0 | 15 | 43 | 0 | 2 | 0 | 432 | 0 | 4 | 204.1 | 5148/6985 | 1832/2934 | - |
| 2026-12-17 | 0 | 15 | 43 | 0 | 2 | 0 | 434 | 0 | 4 | 204.8 | 5165/6985 | 1839/2934 | - |
| 2026-12-18 | 0 | 14 | 43 | 0 | 2 | 0 | 436 | 0 | 4 | 205.6 | 5182/6985 | 1845/2934 | - |
| 2026-12-19 | 0 | 14 | 42 | 0 | 2 | 0 | 438 | 0 | 4 | 206.4 | 5196/6985 | 1850/2934 | - |
| 2026-12-20 | 0 | 14 | 42 | 0 | 2 | 0 | 440 | 0 | 4 | 207.0 | 5211/6985 | 1857/2934 | - |
