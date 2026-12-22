---
module: //ivi/cluster_theme
measured: 2026-12-20
---

# 클러스터 테마

## 정적분석

| 등급 | 규칙 | 내용 | 위치 | 상태 |
|---|---|---|---|---|
| Required | MISRA-C2012-10.3 | 더 좁은 타입으로 암묵적 대입 | monorepo/ivi/cluster_theme/src/cluster_theme_diag.c:599 | 기존 |
| Required | MISRA-C2012-8.4 | 외부 함수의 선언이 보이지 않음 | monorepo/ivi/cluster_theme/src/cluster_theme_input.c:128 | 기존 |
| Required | MISRA-C2012-8.4 | 외부 함수의 선언이 보이지 않음 | monorepo/ivi/cluster_theme/src/cluster_theme_output.c:551 | 기존 |
| Required | MISRA-C2012-8.4 | 외부 함수의 선언이 보이지 않음 | monorepo/ivi/cluster_theme/src/cluster_theme_diag.c:886 | 기존 |
| Required | MISRA-C2012-10.4 | 피연산자의 기본 타입이 서로 다름 | monorepo/ivi/cluster_theme/src/cluster_theme_input.c:411 | 기존 |
| Required | MISRA-C2012-17.7 | 함수 반환값을 사용하지 않음 | monorepo/ivi/cluster_theme/src/cluster_theme_input.c:714 | 기존 |
| Required | MISRA-C2012-10.3 | 더 좁은 타입으로 암묵적 대입 | monorepo/ivi/cluster_theme/src/cluster_theme_input.c:248 | 기존 |
| Advisory | MISRA-C2012-11.5 | void 포인터를 객체 포인터로 변환 | monorepo/ivi/cluster_theme/src/cluster_theme_core.c:454 | 기존 |
| Advisory | MISRA-C2012-12.1 | 연산자 우선순위가 괄호로 드러나지 않음 | monorepo/ivi/cluster_theme/src/cluster_theme_input.c:830 | 기존 |
| Advisory | MISRA-C2012-12.1 | 연산자 우선순위가 괄호로 드러나지 않음 | monorepo/ivi/cluster_theme/src/cluster_theme_output.c:842 | 기존 |
| Advisory | MISRA-C2012-11.5 | void 포인터를 객체 포인터로 변환 | monorepo/ivi/cluster_theme/src/cluster_theme_diag.c:356 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/ivi/cluster_theme/src/cluster_theme_config.c:741 | 기존 |
| Advisory | MISRA-C2012-12.1 | 연산자 우선순위가 괄호로 드러나지 않음 | monorepo/ivi/cluster_theme/src/cluster_theme_core.c:755 | 기존 |
| Advisory | MISRA-C2012-12.1 | 연산자 우선순위가 괄호로 드러나지 않음 | monorepo/ivi/cluster_theme/src/cluster_theme_diag.c:336 | 기존 |
| Advisory | MISRA-C2012-11.5 | void 포인터를 객체 포인터로 변환 | monorepo/ivi/cluster_theme/src/cluster_theme_config.c:196 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/ivi/cluster_theme/src/cluster_theme_output.c:521 | 기존 |
| Advisory | MISRA-C2012-12.1 | 연산자 우선순위가 괄호로 드러나지 않음 | monorepo/ivi/cluster_theme/src/cluster_theme_diag.c:781 | 기존 |
| Advisory | MISRA-C2012-8.9 | 한 함수에서만 쓰는 객체가 파일 범위에 있음 | monorepo/ivi/cluster_theme/src/cluster_theme_diag.c:700 | 기존 |
| Advisory | MISRA-C2012-8.9 | 한 함수에서만 쓰는 객체가 파일 범위에 있음 | monorepo/ivi/cluster_theme/src/cluster_theme_core.c:767 | 기존 |
| Advisory | MISRA-C2012-11.5 | void 포인터를 객체 포인터로 변환 | monorepo/ivi/cluster_theme/src/cluster_theme_output.c:441 | 기존 |
| Advisory | MISRA-C2012-11.5 | void 포인터를 객체 포인터로 변환 | monorepo/ivi/cluster_theme/src/cluster_theme_config.c:89 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/ivi/cluster_theme/src/cluster_theme_diag.c:56 | 기존 |

## 단위테스트

| 전체 | 건너뜀 | 시간(초) |
|---|---|---|
| 66 | 2 | 29.0 |

## 실패한 테스트

실패가 없습니다.

## 커버리지

| 파일 | 구문 | 분기 | MC/DC |
|---|---|---|---|
| monorepo/ivi/cluster_theme/src/cluster_theme_core.c | 243/336 | 83/141 | - |
| monorepo/ivi/cluster_theme/src/cluster_theme_input.c | 147/218 | 49/92 | - |
| monorepo/ivi/cluster_theme/src/cluster_theme_output.c | 139/198 | 47/83 | - |
| monorepo/ivi/cluster_theme/src/cluster_theme_config.c | 89/139 | 29/58 | - |
| monorepo/ivi/cluster_theme/src/cluster_theme_diag.c | 64/99 | 22/42 | - |

## 이력

| 날짜 | Mandatory | Required | Advisory | 신규 | deviation 승인 | deviation 검토 중 | 테스트 | 실패 | 건너뜀 | 시간(초) | 구문 | 분기 | MC/DC |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-23 | 0 | 11 | 18 | 0 | 0 | 0 | 58 | 0 | 2 | 26.0 | 637/990 | 208/416 | - |
| 2026-11-24 | 0 | 9 | 18 | 0 | 0 | 0 | 58 | 0 | 2 | 26.2 | 636/990 | 207/416 | - |
| 2026-11-25 | 0 | 9 | 18 | 0 | 0 | 0 | 59 | 0 | 2 | 26.3 | 636/990 | 208/416 | - |
| 2026-11-26 | 0 | 9 | 18 | 0 | 0 | 0 | 59 | 0 | 2 | 26.4 | 642/990 | 209/416 | - |
| 2026-11-27 | 0 | 10 | 18 | 1 | 0 | 0 | 59 | 0 | 2 | 26.5 | 643/990 | 211/416 | - |
| 2026-11-28 | 0 | 9 | 17 | 0 | 0 | 0 | 60 | 0 | 2 | 26.6 | 646/990 | 213/416 | - |
| 2026-11-29 | 0 | 10 | 17 | 1 | 0 | 0 | 60 | 0 | 2 | 26.7 | 643/990 | 213/416 | - |
| 2026-11-30 | 0 | 9 | 18 | 0 | 0 | 0 | 60 | 0 | 2 | 26.8 | 643/990 | 215/416 | - |
| 2026-12-01 | 0 | 8 | 16 | 0 | 0 | 0 | 60 | 0 | 2 | 26.9 | 648/990 | 214/416 | - |
| 2026-12-02 | 0 | 10 | 16 | 2 | 0 | 0 | 61 | 1 | 2 | 27.0 | 649/990 | 217/416 | - |
| 2026-12-03 | 0 | 8 | 17 | 0 | 0 | 0 | 61 | 0 | 2 | 27.1 | 652/990 | 215/416 | - |
| 2026-12-04 | 0 | 9 | 17 | 1 | 0 | 0 | 61 | 0 | 2 | 27.2 | 651/990 | 216/416 | - |
| 2026-12-05 | 0 | 9 | 17 | 0 | 0 | 0 | 62 | 0 | 2 | 27.3 | 657/990 | 217/416 | - |
| 2026-12-06 | 0 | 9 | 17 | 0 | 0 | 0 | 62 | 0 | 2 | 27.4 | 659/990 | 219/416 | - |
| 2026-12-07 | 0 | 9 | 16 | 0 | 0 | 0 | 62 | 0 | 2 | 27.6 | 661/990 | 219/416 | - |
| 2026-12-08 | 0 | 9 | 16 | 0 | 0 | 0 | 62 | 0 | 2 | 27.7 | 662/990 | 222/416 | - |
| 2026-12-09 | 0 | 8 | 16 | 0 | 0 | 0 | 63 | 0 | 2 | 27.8 | 664/990 | 221/416 | - |
| 2026-12-10 | 0 | 8 | 16 | 0 | 0 | 0 | 63 | 0 | 2 | 27.9 | 664/990 | 222/416 | - |
| 2026-12-11 | 0 | 8 | 16 | 0 | 0 | 0 | 63 | 0 | 2 | 28.0 | 665/990 | 223/416 | - |
| 2026-12-12 | 0 | 8 | 16 | 0 | 0 | 0 | 64 | 0 | 2 | 28.1 | 667/990 | 224/416 | - |
| 2026-12-13 | 0 | 8 | 16 | 0 | 0 | 0 | 64 | 0 | 2 | 28.2 | 669/990 | 225/416 | - |
| 2026-12-14 | 0 | 8 | 16 | 0 | 0 | 0 | 64 | 0 | 2 | 28.3 | 671/990 | 225/416 | - |
| 2026-12-15 | 0 | 7 | 16 | 0 | 0 | 0 | 65 | 0 | 2 | 28.4 | 673/990 | 226/416 | - |
| 2026-12-16 | 0 | 7 | 16 | 0 | 0 | 0 | 65 | 0 | 2 | 28.5 | 675/990 | 227/416 | - |
| 2026-12-17 | 0 | 7 | 15 | 0 | 0 | 0 | 65 | 0 | 2 | 28.6 | 677/990 | 228/416 | - |
| 2026-12-18 | 0 | 7 | 15 | 0 | 0 | 0 | 65 | 0 | 2 | 28.7 | 678/990 | 229/416 | - |
| 2026-12-19 | 0 | 7 | 15 | 0 | 0 | 0 | 66 | 0 | 2 | 28.8 | 680/990 | 230/416 | - |
| 2026-12-20 | 0 | 7 | 15 | 0 | 0 | 0 | 66 | 0 | 2 | 29.0 | 682/990 | 230/416 | - |
