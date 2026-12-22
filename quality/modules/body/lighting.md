---
module: //body/lighting
measured: 2026-12-20
---

# 실내 조명

## 정적분석

| 등급 | 규칙 | 내용 | 위치 | 상태 |
|---|---|---|---|---|
| Required | MISRA-C2012-10.4 | 피연산자의 기본 타입이 서로 다름 | monorepo/body/lighting/src/lighting_config.c:330 | 기존 |
| Required | MISRA-C2012-14.3 | 항상 참 또는 거짓인 조건식 | monorepo/body/lighting/src/lighting_input.c:807 | 기존 |
| Required | MISRA-C2012-10.3 | 더 좁은 타입으로 암묵적 대입 | monorepo/body/lighting/src/lighting_config.c:773 | 기존 |
| Required | MISRA-C2012-10.4 | 피연산자의 기본 타입이 서로 다름 | monorepo/body/lighting/src/lighting_diag.c:624 | 기존 |
| Required | MISRA-C2012-17.7 | 함수 반환값을 사용하지 않음 | monorepo/body/lighting/src/lighting_output.c:840 | 기존 |
| Required | MISRA-C2012-10.3 | 더 좁은 타입으로 암묵적 대입 | monorepo/body/lighting/src/lighting_input.c:967 | 기존 |
| Required | MISRA-C2012-10.3 | 더 좁은 타입으로 암묵적 대입 | monorepo/body/lighting/src/lighting_core.c:390 | 기존 |
| Required | MISRA-C2012-17.7 | 함수 반환값을 사용하지 않음 | monorepo/body/lighting/src/lighting_output.c:230 | 기존 |
| Advisory | MISRA-C2012-2.7 | 사용하지 않는 매개변수 | monorepo/body/lighting/src/lighting_output.c:45 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/body/lighting/src/lighting_input.c:517 | 기존 |
| Advisory | MISRA-C2012-12.1 | 연산자 우선순위가 괄호로 드러나지 않음 | monorepo/body/lighting/src/lighting_core.c:255 | 기존 |
| Advisory | MISRA-C2012-2.7 | 사용하지 않는 매개변수 | monorepo/body/lighting/src/lighting_input.c:256 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/body/lighting/src/lighting_config.c:602 | 기존 |
| Advisory | MISRA-C2012-11.5 | void 포인터를 객체 포인터로 변환 | monorepo/body/lighting/src/lighting_input.c:116 | 기존 |
| Advisory | MISRA-C2012-8.9 | 한 함수에서만 쓰는 객체가 파일 범위에 있음 | monorepo/body/lighting/src/lighting_diag.c:390 | 기존 |
| Advisory | MISRA-C2012-8.9 | 한 함수에서만 쓰는 객체가 파일 범위에 있음 | monorepo/body/lighting/src/lighting_output.c:859 | 기존 |
| Advisory | MISRA-C2012-8.9 | 한 함수에서만 쓰는 객체가 파일 범위에 있음 | monorepo/body/lighting/src/lighting_input.c:627 | 기존 |
| Advisory | MISRA-C2012-2.7 | 사용하지 않는 매개변수 | monorepo/body/lighting/src/lighting_diag.c:522 | 기존 |

## 단위테스트

| 전체 | 건너뜀 | 시간(초) |
|---|---|---|
| 45 | 3 | 18.1 |

## 실패한 테스트

실패가 없습니다.

## 커버리지

| 파일 | 구문 | 분기 | MC/DC |
|---|---|---|---|
| monorepo/body/lighting/src/lighting_core.c | 166/246 | 57/104 | - |
| monorepo/body/lighting/src/lighting_input.c | 101/160 | 33/67 | - |
| monorepo/body/lighting/src/lighting_output.c | 95/145 | 32/61 | - |
| monorepo/body/lighting/src/lighting_config.c | 60/102 | 20/43 | - |
| monorepo/body/lighting/src/lighting_diag.c | 44/73 | 14/30 | - |

## 이력

| 날짜 | Mandatory | Required | Advisory | 신규 | deviation 승인 | deviation 검토 중 | 테스트 | 실패 | 건너뜀 | 시간(초) | 구문 | 분기 | MC/DC |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-23 | 0 | 9 | 11 | 0 | 0 | 0 | 40 | 0 | 3 | 16.3 | 446/726 | 146/305 | - |
| 2026-11-24 | 0 | 9 | 13 | 0 | 0 | 0 | 40 | 0 | 3 | 16.4 | 445/726 | 144/305 | - |
| 2026-11-25 | 0 | 8 | 12 | 0 | 0 | 0 | 40 | 0 | 3 | 16.5 | 447/726 | 145/305 | - |
| 2026-11-26 | 0 | 10 | 11 | 2 | 0 | 0 | 40 | 0 | 3 | 16.5 | 449/726 | 145/305 | - |
| 2026-11-27 | 0 | 9 | 12 | 0 | 0 | 0 | 40 | 0 | 3 | 16.6 | 448/726 | 146/305 | - |
| 2026-11-28 | 0 | 9 | 11 | 0 | 0 | 0 | 41 | 0 | 3 | 16.7 | 449/726 | 145/305 | - |
| 2026-11-29 | 0 | 8 | 11 | 0 | 0 | 0 | 41 | 0 | 3 | 16.8 | 449/726 | 147/305 | - |
| 2026-11-30 | 0 | 9 | 12 | 1 | 0 | 0 | 41 | 0 | 3 | 16.8 | 447/726 | 147/305 | - |
| 2026-12-01 | 0 | 8 | 11 | 0 | 0 | 0 | 41 | 0 | 3 | 16.9 | 448/726 | 149/305 | - |
| 2026-12-02 | 0 | 8 | 12 | 0 | 0 | 0 | 41 | 0 | 3 | 17.0 | 452/726 | 149/305 | - |
| 2026-12-03 | 0 | 9 | 11 | 1 | 0 | 0 | 42 | 0 | 3 | 17.0 | 453/726 | 149/305 | - |
| 2026-12-04 | 0 | 9 | 11 | 0 | 0 | 0 | 42 | 0 | 3 | 17.1 | 451/726 | 150/305 | - |
| 2026-12-05 | 0 | 8 | 12 | 0 | 0 | 0 | 42 | 0 | 3 | 17.2 | 454/726 | 150/305 | - |
| 2026-12-06 | 0 | 9 | 11 | 1 | 0 | 0 | 42 | 1 | 3 | 17.2 | 455/726 | 149/305 | - |
| 2026-12-07 | 0 | 8 | 11 | 0 | 0 | 0 | 42 | 0 | 3 | 17.3 | 457/726 | 151/305 | - |
| 2026-12-08 | 0 | 8 | 11 | 0 | 0 | 0 | 43 | 0 | 3 | 17.4 | 457/726 | 151/305 | - |
| 2026-12-09 | 0 | 9 | 11 | 1 | 0 | 0 | 43 | 0 | 3 | 17.4 | 456/726 | 151/305 | - |
| 2026-12-10 | 0 | 8 | 11 | 0 | 0 | 0 | 43 | 0 | 3 | 17.5 | 459/726 | 152/305 | - |
| 2026-12-11 | 0 | 9 | 11 | 1 | 0 | 0 | 43 | 0 | 3 | 17.6 | 458/726 | 152/305 | - |
| 2026-12-12 | 0 | 8 | 11 | 0 | 0 | 0 | 43 | 0 | 3 | 17.6 | 459/726 | 153/305 | - |
| 2026-12-13 | 0 | 8 | 10 | 0 | 0 | 0 | 44 | 0 | 3 | 17.7 | 461/726 | 153/305 | - |
| 2026-12-14 | 0 | 8 | 11 | 0 | 0 | 0 | 44 | 0 | 3 | 17.8 | 461/726 | 153/305 | - |
| 2026-12-15 | 0 | 8 | 10 | 0 | 0 | 0 | 44 | 0 | 3 | 17.8 | 462/726 | 153/305 | - |
| 2026-12-16 | 0 | 8 | 10 | 0 | 0 | 0 | 44 | 0 | 3 | 17.9 | 462/726 | 154/305 | - |
| 2026-12-17 | 0 | 8 | 10 | 0 | 0 | 0 | 44 | 0 | 3 | 18.0 | 464/726 | 154/305 | - |
| 2026-12-18 | 0 | 8 | 10 | 0 | 0 | 0 | 45 | 0 | 3 | 18.0 | 464/726 | 155/305 | - |
| 2026-12-19 | 0 | 8 | 10 | 0 | 0 | 0 | 45 | 0 | 3 | 18.1 | 465/726 | 155/305 | - |
| 2026-12-20 | 0 | 8 | 10 | 0 | 0 | 0 | 45 | 0 | 3 | 18.1 | 466/726 | 156/305 | - |
