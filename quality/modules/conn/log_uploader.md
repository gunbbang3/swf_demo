---
module: //conn/log_uploader
measured: 2026-12-20
---

# 차량 로그 업로드

## 정적분석

| 등급 | 규칙 | 내용 | 위치 | 상태 |
|---|---|---|---|---|
| Required | MISRA-C2012-14.3 | 항상 참 또는 거짓인 조건식 | monorepo/conn/log_uploader/src/log_uploader_input.c:955 | 기존 |
| Required | MISRA-C2012-21.6 | 표준 입출력 함수 사용 | monorepo/conn/log_uploader/src/log_uploader_diag.c:488 | 기존 |
| Required | MISRA-C2012-10.3 | 더 좁은 타입으로 암묵적 대입 | monorepo/conn/log_uploader/src/log_uploader_diag.c:664 | 기존 |
| Required | MISRA-C2012-10.4 | 피연산자의 기본 타입이 서로 다름 | monorepo/conn/log_uploader/src/log_uploader_output.c:351 | 기존 |
| Required | MISRA-C2012-8.4 | 외부 함수의 선언이 보이지 않음 | monorepo/conn/log_uploader/src/log_uploader_core.c:186 | 기존 |
| Required | MISRA-C2012-14.3 | 항상 참 또는 거짓인 조건식 | monorepo/conn/log_uploader/src/log_uploader_core.c:104 | 기존 |
| Required | MISRA-C2012-8.4 | 외부 함수의 선언이 보이지 않음 | monorepo/conn/log_uploader/src/log_uploader_output.c:579 | 기존 |
| Required | MISRA-C2012-10.4 | 피연산자의 기본 타입이 서로 다름 | monorepo/conn/log_uploader/src/log_uploader_diag.c:263 | 기존 |
| Required | MISRA-C2012-17.7 | 함수 반환값을 사용하지 않음 | monorepo/conn/log_uploader/src/log_uploader_output.c:29 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/conn/log_uploader/src/log_uploader_input.c:197 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/conn/log_uploader/src/log_uploader_core.c:83 | 기존 |
| Advisory | MISRA-C2012-11.5 | void 포인터를 객체 포인터로 변환 | monorepo/conn/log_uploader/src/log_uploader_diag.c:970 | 기존 |
| Advisory | MISRA-C2012-2.7 | 사용하지 않는 매개변수 | monorepo/conn/log_uploader/src/log_uploader_config.c:770 | 기존 |
| Advisory | MISRA-C2012-8.9 | 한 함수에서만 쓰는 객체가 파일 범위에 있음 | monorepo/conn/log_uploader/src/log_uploader_core.c:164 | 기존 |
| Advisory | MISRA-C2012-8.9 | 한 함수에서만 쓰는 객체가 파일 범위에 있음 | monorepo/conn/log_uploader/src/log_uploader_diag.c:61 | 기존 |
| Advisory | MISRA-C2012-8.9 | 한 함수에서만 쓰는 객체가 파일 범위에 있음 | monorepo/conn/log_uploader/src/log_uploader_output.c:368 | 기존 |

## 단위테스트

| 전체 | 건너뜀 | 시간(초) |
|---|---|---|
| 33 | 0 | 15.7 |

## 실패한 테스트

실패가 없습니다.

## 커버리지

| 파일 | 구문 | 분기 | MC/DC |
|---|---|---|---|
| monorepo/conn/log_uploader/src/log_uploader_core.c | 148/197 | 53/83 | - |
| monorepo/conn/log_uploader/src/log_uploader_input.c | 90/128 | 32/54 | - |
| monorepo/conn/log_uploader/src/log_uploader_output.c | 85/116 | 30/49 | - |
| monorepo/conn/log_uploader/src/log_uploader_config.c | 54/81 | 19/34 | - |
| monorepo/conn/log_uploader/src/log_uploader_diag.c | 39/58 | 13/24 | - |

## 이력

| 날짜 | Mandatory | Required | Advisory | 신규 | deviation 승인 | deviation 검토 중 | 테스트 | 실패 | 건너뜀 | 시간(초) | 구문 | 분기 | MC/DC |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-23 | 0 | 13 | 9 | 0 | 0 | 0 | 29 | 0 | 0 | 14.1 | 380/580 | 131/244 | - |
| 2026-11-24 | 0 | 13 | 8 | 0 | 0 | 0 | 29 | 0 | 0 | 14.2 | 382/580 | 131/244 | - |
| 2026-11-25 | 0 | 13 | 9 | 0 | 0 | 0 | 29 | 0 | 0 | 14.2 | 383/580 | 133/244 | - |
| 2026-11-26 | 0 | 12 | 9 | 0 | 0 | 0 | 29 | 0 | 0 | 14.3 | 384/580 | 133/244 | - |
| 2026-11-27 | 0 | 13 | 8 | 1 | 0 | 0 | 30 | 0 | 0 | 14.3 | 387/580 | 133/244 | - |
| 2026-11-28 | 0 | 12 | 9 | 0 | 0 | 0 | 30 | 0 | 0 | 14.4 | 390/580 | 135/244 | - |
| 2026-11-29 | 0 | 11 | 9 | 0 | 0 | 0 | 30 | 0 | 0 | 14.5 | 391/580 | 134/244 | - |
| 2026-11-30 | 0 | 11 | 8 | 0 | 0 | 0 | 30 | 0 | 0 | 14.5 | 391/580 | 135/244 | - |
| 2026-12-01 | 0 | 11 | 9 | 0 | 0 | 0 | 30 | 0 | 0 | 14.6 | 392/580 | 135/244 | - |
| 2026-12-02 | 0 | 11 | 8 | 0 | 0 | 0 | 30 | 0 | 0 | 14.6 | 392/580 | 136/244 | - |
| 2026-12-03 | 0 | 10 | 8 | 0 | 0 | 0 | 31 | 0 | 0 | 14.7 | 396/580 | 137/244 | - |
| 2026-12-04 | 0 | 11 | 8 | 1 | 0 | 0 | 31 | 0 | 0 | 14.7 | 397/580 | 137/244 | - |
| 2026-12-05 | 0 | 10 | 8 | 0 | 0 | 0 | 31 | 0 | 0 | 14.8 | 398/580 | 138/244 | - |
| 2026-12-06 | 0 | 11 | 8 | 1 | 0 | 0 | 31 | 0 | 0 | 14.9 | 398/580 | 138/244 | - |
| 2026-12-07 | 0 | 10 | 8 | 0 | 0 | 0 | 31 | 0 | 0 | 14.9 | 399/580 | 139/244 | - |
| 2026-12-08 | 0 | 10 | 7 | 0 | 0 | 0 | 31 | 0 | 0 | 15.0 | 400/580 | 140/244 | - |
| 2026-12-09 | 0 | 11 | 8 | 1 | 0 | 0 | 31 | 0 | 0 | 15.0 | 402/580 | 140/244 | - |
| 2026-12-10 | 0 | 10 | 7 | 0 | 0 | 0 | 32 | 0 | 0 | 15.1 | 403/580 | 140/244 | - |
| 2026-12-11 | 0 | 10 | 8 | 0 | 0 | 0 | 32 | 0 | 0 | 15.2 | 405/580 | 142/244 | - |
| 2026-12-12 | 0 | 10 | 7 | 0 | 0 | 0 | 32 | 0 | 0 | 15.2 | 406/580 | 142/244 | - |
| 2026-12-13 | 0 | 10 | 7 | 0 | 0 | 0 | 32 | 0 | 0 | 15.3 | 407/580 | 142/244 | - |
| 2026-12-14 | 0 | 10 | 7 | 0 | 0 | 0 | 32 | 0 | 0 | 15.3 | 409/580 | 143/244 | - |
| 2026-12-15 | 0 | 9 | 7 | 0 | 0 | 0 | 32 | 0 | 0 | 15.4 | 410/580 | 144/244 | - |
| 2026-12-16 | 0 | 10 | 7 | 1 | 0 | 0 | 32 | 0 | 0 | 15.4 | 411/580 | 144/244 | - |
| 2026-12-17 | 0 | 9 | 7 | 0 | 0 | 0 | 33 | 0 | 0 | 15.5 | 413/580 | 145/244 | - |
| 2026-12-18 | 0 | 9 | 7 | 0 | 0 | 0 | 33 | 0 | 0 | 15.6 | 414/580 | 146/244 | - |
| 2026-12-19 | 0 | 9 | 7 | 0 | 0 | 0 | 33 | 0 | 0 | 15.6 | 415/580 | 146/244 | - |
| 2026-12-20 | 0 | 9 | 7 | 0 | 0 | 0 | 33 | 0 | 0 | 15.7 | 416/580 | 147/244 | - |
