---
module: //ivi/voice
measured: 2026-12-17
---

# 음성 비서

## 정적분석

| 등급 | 규칙 | 내용 | 위치 | 상태 |
|---|---|---|---|---|
| Required | MISRA-C2012-17.7 | 함수 반환값을 사용하지 않음 | monorepo/ivi/voice/src/voice_input.c:395 | 기존 |
| Required | MISRA-C2012-8.4 | 외부 함수의 선언이 보이지 않음 | monorepo/ivi/voice/src/voice_core.c:838 | 기존 |
| Required | MISRA-C2012-10.3 | 더 좁은 타입으로 암묵적 대입 | monorepo/ivi/voice/src/voice_output.c:226 | 기존 |
| Required | MISRA-C2012-10.3 | 더 좁은 타입으로 암묵적 대입 | monorepo/ivi/voice/src/voice_output.c:943 | 기존 |
| Required | MISRA-C2012-17.7 | 함수 반환값을 사용하지 않음 | monorepo/ivi/voice/src/voice_output.c:297 | 기존 |
| Required | MISRA-C2012-17.7 | 함수 반환값을 사용하지 않음 | monorepo/ivi/voice/src/voice_config.c:823 | 기존 |
| Required | MISRA-C2012-10.3 | 더 좁은 타입으로 암묵적 대입 | monorepo/ivi/voice/src/voice_diag.c:684 | 기존 |
| Required | MISRA-C2012-8.4 | 외부 함수의 선언이 보이지 않음 | monorepo/ivi/voice/src/voice_output.c:296 | 기존 |
| Required | MISRA-C2012-14.3 | 항상 참 또는 거짓인 조건식 | monorepo/ivi/voice/src/voice_core.c:373 | 기존 |
| Required | MISRA-C2012-8.4 | 외부 함수의 선언이 보이지 않음 | monorepo/ivi/voice/src/voice_output.c:394 | 기존 |
| Required | MISRA-C2012-8.4 | 외부 함수의 선언이 보이지 않음 | monorepo/ivi/voice/src/voice_diag.c:143 | 기존 |
| Required | MISRA-C2012-17.7 | 함수 반환값을 사용하지 않음 | monorepo/ivi/voice/src/voice_config.c:549 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/ivi/voice/src/voice_output.c:286 | 기존 |
| Advisory | MISRA-C2012-8.9 | 한 함수에서만 쓰는 객체가 파일 범위에 있음 | monorepo/ivi/voice/src/voice_input.c:917 | 기존 |
| Advisory | MISRA-C2012-2.7 | 사용하지 않는 매개변수 | monorepo/ivi/voice/src/voice_diag.c:831 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/ivi/voice/src/voice_diag.c:649 | 기존 |
| Advisory | MISRA-C2012-11.5 | void 포인터를 객체 포인터로 변환 | monorepo/ivi/voice/src/voice_diag.c:814 | 기존 |
| Advisory | MISRA-C2012-2.7 | 사용하지 않는 매개변수 | monorepo/ivi/voice/src/voice_output.c:812 | 기존 |
| Advisory | MISRA-C2012-12.1 | 연산자 우선순위가 괄호로 드러나지 않음 | monorepo/ivi/voice/src/voice_input.c:39 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/ivi/voice/src/voice_input.c:389 | 기존 |
| Advisory | MISRA-C2012-11.5 | void 포인터를 객체 포인터로 변환 | monorepo/ivi/voice/src/voice_input.c:100 | 기존 |
| Advisory | MISRA-C2012-2.7 | 사용하지 않는 매개변수 | monorepo/ivi/voice/src/voice_core.c:481 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/ivi/voice/src/voice_output.c:936 | 기존 |
| Advisory | MISRA-C2012-12.1 | 연산자 우선순위가 괄호로 드러나지 않음 | monorepo/ivi/voice/src/voice_core.c:608 | 기존 |
| Advisory | MISRA-C2012-12.1 | 연산자 우선순위가 괄호로 드러나지 않음 | monorepo/ivi/voice/src/voice_input.c:412 | 기존 |
| Advisory | MISRA-C2012-11.5 | void 포인터를 객체 포인터로 변환 | monorepo/ivi/voice/src/voice_diag.c:239 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/ivi/voice/src/voice_core.c:903 | 기존 |
| Advisory | MISRA-C2012-8.9 | 한 함수에서만 쓰는 객체가 파일 범위에 있음 | monorepo/ivi/voice/src/voice_input.c:89 | 기존 |
| Advisory | MISRA-C2012-2.7 | 사용하지 않는 매개변수 | monorepo/ivi/voice/src/voice_output.c:959 | 기존 |
| Advisory | MISRA-C2012-12.1 | 연산자 우선순위가 괄호로 드러나지 않음 | monorepo/ivi/voice/src/voice_core.c:927 | 기존 |
| Advisory | MISRA-C2012-11.5 | void 포인터를 객체 포인터로 변환 | monorepo/ivi/voice/src/voice_diag.c:27 | 기존 |
| Advisory | MISRA-C2012-11.5 | void 포인터를 객체 포인터로 변환 | monorepo/ivi/voice/src/voice_output.c:838 | 기존 |
| Advisory | MISRA-C2012-11.5 | void 포인터를 객체 포인터로 변환 | monorepo/ivi/voice/src/voice_output.c:365 | 기존 |
| Advisory | MISRA-C2012-12.1 | 연산자 우선순위가 괄호로 드러나지 않음 | monorepo/ivi/voice/src/voice_core.c:524 | 기존 |
| Advisory | MISRA-C2012-12.1 | 연산자 우선순위가 괄호로 드러나지 않음 | monorepo/ivi/voice/src/voice_diag.c:523 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/ivi/voice/src/voice_input.c:822 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/ivi/voice/src/voice_config.c:114 | 기존 |

## 단위테스트

| 전체 | 건너뜀 | 시간(초) |
|---|---|---|
| 217 | 3 | 95.6 |

## 실패한 테스트

실패가 없습니다.

## 커버리지

| 파일 | 구문 | 분기 | MC/DC |
|---|---|---|---|
| monorepo/ivi/voice/src/voice_core.c | 762/1038 | 270/436 | - |
| monorepo/ivi/voice/src/voice_input.c | 460/671 | 161/282 | - |
| monorepo/ivi/voice/src/voice_output.c | 436/610 | 154/256 | - |
| monorepo/ivi/voice/src/voice_config.c | 280/427 | 97/179 | - |
| monorepo/ivi/voice/src/voice_diag.c | 204/305 | 71/128 | - |

## 이력

| 날짜 | Mandatory | Required | Advisory | 신규 | deviation 승인 | deviation 검토 중 | 테스트 | 실패 | 건너뜀 | 시간(초) | 구문 | 분기 | MC/DC |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-23 | 0 | 14 | 31 | 0 | 0 | 0 | 191 | 1 | 3 | 86.0 | 2059/3051 | 709/1281 | - |
| 2026-11-24 | 0 | 14 | 29 | 0 | 0 | 0 | 192 | 0 | 3 | 86.4 | 2049/3051 | 713/1281 | - |
| 2026-11-25 | 0 | 15 | 29 | 1 | 0 | 0 | 193 | 0 | 3 | 86.7 | 2065/3051 | 706/1281 | - |
| 2026-11-26 | 0 | 15 | 30 | 0 | 0 | 0 | 194 | 0 | 3 | 87.1 | 2059/3051 | 715/1281 | - |
| 2026-11-27 | 0 | 15 | 29 | 0 | 0 | 0 | 195 | 0 | 3 | 87.4 | 2057/3051 | 712/1281 | - |
| 2026-11-28 | 0 | 15 | 29 | 0 | 0 | 0 | 196 | 0 | 3 | 87.8 | 2057/3051 | 721/1281 | - |
| 2026-11-29 | 0 | 14 | 29 | 0 | 0 | 0 | 197 | 0 | 3 | 88.1 | 2072/3051 | 723/1281 | - |
| 2026-11-30 | 0 | 14 | 29 | 0 | 0 | 0 | 198 | 0 | 3 | 88.5 | 2061/3051 | 717/1281 | - |
| 2026-12-01 | 0 | 14 | 29 | 0 | 0 | 0 | 199 | 1 | 3 | 88.8 | 2084/3051 | 716/1281 | - |
| 2026-12-02 | 0 | 14 | 28 | 0 | 0 | 0 | 200 | 0 | 3 | 89.2 | 2076/3051 | 719/1281 | - |
| 2026-12-03 | 0 | 14 | 28 | 0 | 0 | 0 | 201 | 0 | 3 | 89.5 | 2087/3051 | 727/1281 | - |
| 2026-12-04 | 0 | 13 | 28 | 0 | 0 | 0 | 202 | 0 | 3 | 89.9 | 2082/3051 | 723/1281 | - |
| 2026-12-05 | 0 | 13 | 28 | 0 | 0 | 0 | 203 | 0 | 3 | 90.3 | 2094/3051 | 731/1281 | - |
| 2026-12-06 | 0 | 13 | 27 | 0 | 0 | 0 | 203 | 0 | 3 | 90.6 | 2094/3051 | 732/1281 | - |
| 2026-12-07 | 0 | 13 | 28 | 0 | 0 | 0 | 204 | 0 | 3 | 91.0 | 2096/3051 | 728/1281 | - |
| 2026-12-08 | 0 | 14 | 28 | 1 | 0 | 0 | 205 | 0 | 3 | 91.3 | 2094/3051 | 732/1281 | - |
| 2026-12-09 | 0 | 13 | 27 | 0 | 0 | 0 | 206 | 0 | 3 | 91.7 | 2099/3051 | 733/1281 | - |
| 2026-12-10 | 0 | 13 | 27 | 0 | 0 | 0 | 207 | 0 | 3 | 92.0 | 2100/3051 | 738/1281 | - |
| 2026-12-11 | 0 | 13 | 27 | 0 | 0 | 0 | 208 | 0 | 3 | 92.4 | 2109/3051 | 737/1281 | - |
| 2026-12-12 | 0 | 13 | 26 | 0 | 0 | 0 | 209 | 0 | 3 | 92.7 | 2110/3051 | 740/1281 | - |
| 2026-12-13 | 0 | 13 | 26 | 0 | 0 | 0 | 210 | 0 | 3 | 93.1 | 2116/3051 | 741/1281 | - |
| 2026-12-14 | 0 | 13 | 26 | 0 | 0 | 0 | 211 | 0 | 3 | 93.4 | 2123/3051 | 744/1281 | - |
| 2026-12-15 | 0 | 13 | 26 | 0 | 0 | 0 | 212 | 0 | 3 | 93.8 | 2121/3051 | 744/1281 | - |
| 2026-12-16 | 0 | 12 | 26 | 0 | 0 | 0 | 213 | 0 | 3 | 94.1 | 2127/3051 | 746/1281 | - |
| 2026-12-17 | 0 | 12 | 25 | 0 | 0 | 0 | 217 | 0 | 3 | 95.6 | 2142/3051 | 753/1281 | - |
