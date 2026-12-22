---
module: //conn/gateway_fw
measured: 2026-12-20
---

# CAN 게이트웨이

## 정적분석

| 등급 | 규칙 | 내용 | 위치 | 상태 |
|---|---|---|---|---|
| Required | MISRA-C2012-17.7 | 함수 반환값을 사용하지 않음 | monorepo/conn/gateway_fw/src/gateway_fw_diag.c:306 | 신규 |
| Required | MISRA-C2012-10.3 | 더 좁은 타입으로 암묵적 대입 | monorepo/conn/gateway_fw/src/gateway_fw_diag.c:915 | 기존 |
| Required | MISRA-C2012-10.3 | 더 좁은 타입으로 암묵적 대입 | monorepo/conn/gateway_fw/src/gateway_fw_diag.c:101 | 기존 |
| Required | MISRA-C2012-10.4 | 피연산자의 기본 타입이 서로 다름 | monorepo/conn/gateway_fw/src/gateway_fw_output.c:407 | 기존 |
| Required | MISRA-C2012-10.3 | 더 좁은 타입으로 암묵적 대입 | monorepo/conn/gateway_fw/src/gateway_fw_core.c:961 | deviation 검토 중 |
| Required | MISRA-C2012-17.7 | 함수 반환값을 사용하지 않음 | monorepo/conn/gateway_fw/src/gateway_fw_core.c:655 | deviation 승인 |
| Required | MISRA-C2012-8.4 | 외부 함수의 선언이 보이지 않음 | monorepo/conn/gateway_fw/src/gateway_fw_output.c:510 | deviation 승인 |
| Advisory | MISRA-C2012-8.9 | 한 함수에서만 쓰는 객체가 파일 범위에 있음 | monorepo/conn/gateway_fw/src/gateway_fw_core.c:894 | 기존 |
| Advisory | MISRA-C2012-2.7 | 사용하지 않는 매개변수 | monorepo/conn/gateway_fw/src/gateway_fw_config.c:901 | 기존 |
| Advisory | MISRA-C2012-11.5 | void 포인터를 객체 포인터로 변환 | monorepo/conn/gateway_fw/src/gateway_fw_core.c:342 | 기존 |
| Advisory | MISRA-C2012-12.1 | 연산자 우선순위가 괄호로 드러나지 않음 | monorepo/conn/gateway_fw/src/gateway_fw_core.c:687 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/conn/gateway_fw/src/gateway_fw_core.c:525 | 기존 |
| Advisory | MISRA-C2012-2.7 | 사용하지 않는 매개변수 | monorepo/conn/gateway_fw/src/gateway_fw_config.c:798 | 기존 |
| Advisory | MISRA-C2012-2.7 | 사용하지 않는 매개변수 | monorepo/conn/gateway_fw/src/gateway_fw_diag.c:441 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/conn/gateway_fw/src/gateway_fw_output.c:943 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/conn/gateway_fw/src/gateway_fw_output.c:571 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/conn/gateway_fw/src/gateway_fw_diag.c:578 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/conn/gateway_fw/src/gateway_fw_input.c:68 | 기존 |
| Advisory | MISRA-C2012-2.7 | 사용하지 않는 매개변수 | monorepo/conn/gateway_fw/src/gateway_fw_diag.c:501 | 기존 |
| Advisory | MISRA-C2012-2.7 | 사용하지 않는 매개변수 | monorepo/conn/gateway_fw/src/gateway_fw_diag.c:815 | 기존 |

## 단위테스트

| 전체 | 건너뜀 | 시간(초) |
|---|---|---|
| 192 | 1 | 92.7 |

## 실패한 테스트

실패가 없습니다.

## 커버리지

| 파일 | 구문 | 분기 | MC/DC |
|---|---|---|---|
| monorepo/conn/gateway_fw/src/gateway_fw_core.c | 970/1011 | 387/425 | 391/506 |
| monorepo/conn/gateway_fw/src/gateway_fw_input.c | 596/655 | 237/275 | 236/327 |
| monorepo/conn/gateway_fw/src/gateway_fw_output.c | 560/595 | 223/250 | 225/298 |
| monorepo/conn/gateway_fw/src/gateway_fw_config.c | 368/417 | 146/175 | 145/208 |
| monorepo/conn/gateway_fw/src/gateway_fw_diag.c | 265/298 | 106/125 | 104/149 |

## 이력

| 날짜 | Mandatory | Required | Advisory | 신규 | deviation 승인 | deviation 검토 중 | 테스트 | 실패 | 건너뜀 | 시간(초) | 구문 | 분기 | MC/DC |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-23 | 0 | 4 | 16 | 0 | 2 | 0 | 169 | 0 | 1 | 83.4 | 2714/2976 | 1071/1250 | 1065/1488 |
| 2026-11-24 | 0 | 3 | 15 | 0 | 2 | 0 | 170 | 1 | 1 | 83.8 | 2700/2976 | 1081/1250 | 1064/1488 |
| 2026-11-25 | 0 | 4 | 15 | 1 | 2 | 0 | 171 | 0 | 1 | 84.1 | 2720/2976 | 1075/1250 | 1076/1488 |
| 2026-11-26 | 0 | 4 | 15 | 0 | 2 | 0 | 172 | 0 | 1 | 84.5 | 2727/2976 | 1083/1250 | 1064/1488 |
| 2026-11-27 | 0 | 4 | 16 | 0 | 2 | 0 | 172 | 0 | 1 | 84.8 | 2724/2976 | 1074/1250 | 1079/1488 |
| 2026-11-28 | 0 | 3 | 15 | 0 | 2 | 0 | 173 | 0 | 1 | 85.1 | 2708/2976 | 1082/1250 | 1080/1488 |
| 2026-11-29 | 0 | 5 | 15 | 2 | 2 | 0 | 174 | 0 | 1 | 85.5 | 2727/2976 | 1081/1250 | 1071/1488 |
| 2026-11-30 | 0 | 4 | 15 | 0 | 2 | 0 | 175 | 0 | 1 | 85.8 | 2731/2976 | 1083/1250 | 1075/1488 |
| 2026-12-01 | 0 | 4 | 15 | 0 | 2 | 0 | 176 | 0 | 1 | 86.2 | 2718/2976 | 1085/1250 | 1083/1488 |
| 2026-12-02 | 0 | 4 | 15 | 0 | 2 | 0 | 177 | 0 | 1 | 86.5 | 2729/2976 | 1088/1250 | 1076/1488 |
| 2026-12-03 | 0 | 4 | 15 | 0 | 2 | 0 | 177 | 0 | 1 | 86.9 | 2724/2976 | 1084/1250 | 1077/1488 |
| 2026-12-04 | 0 | 5 | 15 | 1 | 2 | 0 | 178 | 0 | 1 | 87.2 | 2734/2976 | 1085/1250 | 1082/1488 |
| 2026-12-05 | 0 | 4 | 15 | 0 | 2 | 0 | 179 | 0 | 1 | 87.6 | 2728/2976 | 1082/1250 | 1084/1488 |
| 2026-12-06 | 0 | 4 | 15 | 0 | 2 | 0 | 180 | 0 | 1 | 87.9 | 2728/2976 | 1090/1250 | 1083/1488 |
| 2026-12-07 | 0 | 4 | 14 | 0 | 2 | 0 | 181 | 0 | 1 | 88.2 | 2740/2976 | 1087/1250 | 1086/1488 |
| 2026-12-08 | 0 | 4 | 14 | 0 | 2 | 0 | 182 | 0 | 1 | 88.6 | 2741/2976 | 1090/1250 | 1084/1488 |
| 2026-12-09 | 0 | 4 | 14 | 0 | 2 | 0 | 183 | 0 | 1 | 88.9 | 2737/2976 | 1089/1250 | 1087/1488 |
| 2026-12-10 | 0 | 4 | 14 | 0 | 2 | 1 | 183 | 0 | 1 | 89.3 | 2738/2976 | 1091/1250 | 1086/1488 |
| 2026-12-11 | 0 | 4 | 14 | 0 | 2 | 1 | 184 | 0 | 1 | 89.6 | 2743/2976 | 1092/1250 | 1089/1488 |
| 2026-12-12 | 0 | 4 | 14 | 0 | 2 | 1 | 185 | 0 | 1 | 90.0 | 2742/2976 | 1090/1250 | 1092/1488 |
| 2026-12-13 | 0 | 4 | 13 | 0 | 2 | 1 | 186 | 0 | 1 | 90.3 | 2746/2976 | 1091/1250 | 1093/1488 |
| 2026-12-14 | 0 | 4 | 14 | 0 | 2 | 1 | 187 | 0 | 1 | 90.6 | 2746/2976 | 1092/1250 | 1093/1488 |
| 2026-12-15 | 0 | 4 | 14 | 0 | 2 | 1 | 188 | 0 | 1 | 91.0 | 2751/2976 | 1093/1250 | 1096/1488 |
| 2026-12-16 | 0 | 4 | 13 | 0 | 2 | 1 | 189 | 0 | 1 | 91.3 | 2749/2976 | 1095/1250 | 1096/1488 |
| 2026-12-17 | 0 | 4 | 13 | 0 | 2 | 1 | 189 | 0 | 1 | 91.7 | 2752/2976 | 1095/1250 | 1098/1488 |
| 2026-12-18 | 0 | 4 | 13 | 0 | 2 | 1 | 190 | 0 | 1 | 92.0 | 2754/2976 | 1097/1250 | 1099/1488 |
| 2026-12-19 | 0 | 4 | 13 | 0 | 2 | 1 | 191 | 0 | 1 | 92.4 | 2757/2976 | 1098/1250 | 1100/1488 |
| 2026-12-20 | 0 | 5 | 13 | 1 | 2 | 1 | 192 | 0 | 1 | 92.7 | 2759/2976 | 1099/1250 | 1101/1488 |
