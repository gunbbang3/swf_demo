---
module: //conn/ota_client
measured: 2026-12-20
---

# OTA 클라이언트

## 정적분석

| 등급 | 규칙 | 내용 | 위치 | 상태 |
|---|---|---|---|---|
| Required | MISRA-C2012-10.3 | 더 좁은 타입으로 암묵적 대입 | monorepo/conn/ota_client/src/ota_client_output.c:280 | 기존 |
| Required | MISRA-C2012-8.4 | 외부 함수의 선언이 보이지 않음 | monorepo/conn/ota_client/src/ota_client_config.c:343 | 기존 |
| Required | MISRA-C2012-8.4 | 외부 함수의 선언이 보이지 않음 | monorepo/conn/ota_client/src/ota_client_diag.c:620 | 기존 |
| Required | MISRA-C2012-10.4 | 피연산자의 기본 타입이 서로 다름 | monorepo/conn/ota_client/src/ota_client_core.c:723 | 기존 |
| Required | MISRA-C2012-17.7 | 함수 반환값을 사용하지 않음 | monorepo/conn/ota_client/src/ota_client_core.c:867 | deviation 승인 |
| Advisory | MISRA-C2012-2.7 | 사용하지 않는 매개변수 | monorepo/conn/ota_client/src/ota_client_diag.c:40 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/conn/ota_client/src/ota_client_diag.c:489 | 기존 |
| Advisory | MISRA-C2012-8.9 | 한 함수에서만 쓰는 객체가 파일 범위에 있음 | monorepo/conn/ota_client/src/ota_client_diag.c:373 | 기존 |
| Advisory | MISRA-C2012-2.7 | 사용하지 않는 매개변수 | monorepo/conn/ota_client/src/ota_client_diag.c:305 | 기존 |
| Advisory | MISRA-C2012-8.9 | 한 함수에서만 쓰는 객체가 파일 범위에 있음 | monorepo/conn/ota_client/src/ota_client_config.c:65 | 기존 |
| Advisory | MISRA-C2012-11.5 | void 포인터를 객체 포인터로 변환 | monorepo/conn/ota_client/src/ota_client_config.c:459 | 기존 |
| Advisory | MISRA-C2012-12.1 | 연산자 우선순위가 괄호로 드러나지 않음 | monorepo/conn/ota_client/src/ota_client_output.c:573 | 기존 |
| Advisory | MISRA-C2012-11.5 | void 포인터를 객체 포인터로 변환 | monorepo/conn/ota_client/src/ota_client_config.c:791 | 기존 |
| Advisory | MISRA-C2012-8.9 | 한 함수에서만 쓰는 객체가 파일 범위에 있음 | monorepo/conn/ota_client/src/ota_client_input.c:717 | 기존 |
| Advisory | MISRA-C2012-8.9 | 한 함수에서만 쓰는 객체가 파일 범위에 있음 | monorepo/conn/ota_client/src/ota_client_diag.c:773 | 기존 |
| Advisory | MISRA-C2012-8.9 | 한 함수에서만 쓰는 객체가 파일 범위에 있음 | monorepo/conn/ota_client/src/ota_client_core.c:786 | 기존 |
| Advisory | MISRA-C2012-8.9 | 한 함수에서만 쓰는 객체가 파일 범위에 있음 | monorepo/conn/ota_client/src/ota_client_config.c:172 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/conn/ota_client/src/ota_client_output.c:402 | 기존 |
| Advisory | MISRA-C2012-8.9 | 한 함수에서만 쓰는 객체가 파일 범위에 있음 | monorepo/conn/ota_client/src/ota_client_input.c:812 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/conn/ota_client/src/ota_client_output.c:805 | 기존 |
| Advisory | MISRA-C2012-2.7 | 사용하지 않는 매개변수 | monorepo/conn/ota_client/src/ota_client_diag.c:117 | 기존 |

## 단위테스트

| 전체 | 건너뜀 | 시간(초) |
|---|---|---|
| 175 | 1 | 77.4 |

## 실패한 테스트

| 테스트 | 타깃 | 내용 |
|---|---|---|
| 재시도 / 서명 검증 실패 후 | //conn/ota_client:test_diag | expected 3 retries, got 2 |
| 오류 복구 / 전원 차단 후 재개 | //conn/ota_client:test_output | expected RESUME, got RESTART |

## 커버리지

| 파일 | 구문 | 분기 | MC/DC |
|---|---|---|---|
| monorepo/conn/ota_client/src/ota_client_core.c | 1177/1252 | 446/526 | 453/627 |
| monorepo/conn/ota_client/src/ota_client_input.c | 722/810 | 271/340 | 272/405 |
| monorepo/conn/ota_client/src/ota_client_output.c | 679/737 | 256/309 | 259/368 |
| monorepo/conn/ota_client/src/ota_client_config.c | 445/516 | 167/217 | 166/258 |
| monorepo/conn/ota_client/src/ota_client_diag.c | 321/368 | 121/155 | 121/184 |

## 이력

| 날짜 | Mandatory | Required | Advisory | 신규 | deviation 승인 | deviation 검토 중 | 테스트 | 실패 | 건너뜀 | 시간(초) | 구문 | 분기 | MC/DC |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-23 | 0 | 8 | 18 | 0 | 1 | 0 | 154 | 0 | 1 | 69.7 | 3203/3683 | 1193/1547 | 1175/1842 |
| 2026-11-24 | 0 | 6 | 18 | 0 | 1 | 0 | 155 | 0 | 1 | 69.9 | 3206/3683 | 1207/1547 | 1182/1842 |
| 2026-11-25 | 0 | 6 | 18 | 0 | 1 | 0 | 156 | 0 | 1 | 70.2 | 3204/3683 | 1200/1547 | 1178/1842 |
| 2026-11-26 | 0 | 6 | 18 | 0 | 1 | 0 | 156 | 0 | 1 | 70.5 | 3215/3683 | 1204/1547 | 1187/1842 |
| 2026-11-27 | 0 | 7 | 18 | 1 | 1 | 0 | 157 | 0 | 1 | 70.8 | 3240/3683 | 1204/1547 | 1196/1842 |
| 2026-11-28 | 0 | 6 | 19 | 0 | 1 | 0 | 158 | 0 | 1 | 71.1 | 3225/3683 | 1201/1547 | 1205/1842 |
| 2026-11-29 | 0 | 6 | 18 | 0 | 1 | 0 | 159 | 0 | 1 | 71.4 | 3235/3683 | 1207/1547 | 1199/1842 |
| 2026-11-30 | 0 | 6 | 19 | 0 | 1 | 0 | 159 | 0 | 1 | 71.7 | 3231/3683 | 1209/1547 | 1197/1842 |
| 2026-12-01 | 0 | 7 | 18 | 1 | 1 | 0 | 160 | 0 | 1 | 72.0 | 3238/3683 | 1211/1547 | 1208/1842 |
| 2026-12-02 | 0 | 5 | 18 | 0 | 1 | 0 | 161 | 1 | 1 | 72.2 | 3245/3683 | 1215/1547 | 1216/1842 |
| 2026-12-03 | 0 | 5 | 18 | 0 | 1 | 0 | 162 | 0 | 1 | 72.5 | 3250/3683 | 1222/1547 | 1219/1842 |
| 2026-12-04 | 0 | 5 | 18 | 0 | 1 | 0 | 163 | 0 | 1 | 72.8 | 3268/3683 | 1218/1547 | 1214/1842 |
| 2026-12-05 | 0 | 6 | 18 | 1 | 1 | 0 | 163 | 0 | 1 | 73.1 | 3273/3683 | 1228/1547 | 1226/1842 |
| 2026-12-06 | 0 | 6 | 18 | 0 | 1 | 0 | 164 | 0 | 1 | 73.4 | 3274/3683 | 1225/1547 | 1226/1842 |
| 2026-12-07 | 0 | 5 | 18 | 0 | 1 | 0 | 165 | 0 | 1 | 73.7 | 3276/3683 | 1233/1547 | 1225/1842 |
| 2026-12-08 | 0 | 6 | 17 | 1 | 1 | 0 | 166 | 0 | 1 | 74.0 | 3287/3683 | 1235/1547 | 1232/1842 |
| 2026-12-09 | 0 | 5 | 17 | 0 | 1 | 0 | 166 | 0 | 1 | 74.2 | 3282/3683 | 1233/1547 | 1238/1842 |
| 2026-12-10 | 0 | 6 | 17 | 1 | 1 | 0 | 167 | 0 | 1 | 74.5 | 3295/3683 | 1239/1547 | 1241/1842 |
| 2026-12-11 | 0 | 5 | 17 | 0 | 1 | 0 | 168 | 0 | 1 | 74.8 | 3303/3683 | 1241/1547 | 1237/1842 |
| 2026-12-12 | 0 | 5 | 17 | 0 | 1 | 0 | 169 | 0 | 1 | 75.1 | 3298/3683 | 1240/1547 | 1245/1842 |
| 2026-12-13 | 0 | 5 | 17 | 0 | 1 | 0 | 170 | 0 | 1 | 75.4 | 3309/3683 | 1246/1547 | 1245/1842 |
| 2026-12-14 | 0 | 5 | 17 | 0 | 1 | 0 | 170 | 0 | 1 | 75.7 | 3310/3683 | 1247/1547 | 1249/1842 |
| 2026-12-15 | 0 | 5 | 17 | 0 | 1 | 0 | 171 | 0 | 1 | 76.0 | 3321/3683 | 1250/1547 | 1255/1842 |
| 2026-12-16 | 0 | 5 | 17 | 0 | 1 | 0 | 172 | 0 | 1 | 76.2 | 3322/3683 | 1250/1547 | 1257/1842 |
| 2026-12-17 | 0 | 4 | 16 | 0 | 1 | 0 | 173 | 0 | 1 | 76.5 | 3328/3683 | 1254/1547 | 1262/1842 |
| 2026-12-18 | 0 | 4 | 16 | 0 | 1 | 0 | 173 | 0 | 1 | 76.8 | 3334/3683 | 1256/1547 | 1264/1842 |
| 2026-12-19 | 0 | 4 | 16 | 0 | 1 | 0 | 174 | 2 | 1 | 77.1 | 3340/3683 | 1258/1547 | 1267/1842 |
| 2026-12-20 | 0 | 4 | 16 | 0 | 1 | 0 | 175 | 2 | 1 | 77.4 | 3344/3683 | 1261/1547 | 1271/1842 |
