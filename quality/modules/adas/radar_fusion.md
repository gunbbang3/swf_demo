---
module: //adas/radar_fusion
measured: 2026-12-20
---

# 전방 레이더 융합

## 정적분석

| 등급 | 규칙 | 내용 | 위치 | 상태 |
|---|---|---|---|---|
| Mandatory | MISRA-C2012-9.1 | 초기화 전에 지역 변수를 읽음 | monorepo/adas/radar_fusion/src/radar_fusion_core.c:421 | 신규 |
| Required | MISRA-C2012-14.3 | 항상 참 또는 거짓인 조건식 | monorepo/adas/radar_fusion/src/radar_fusion_output.c:752 | 신규 |
| Required | MISRA-C2012-10.4 | 피연산자의 기본 타입이 서로 다름 | monorepo/adas/radar_fusion/src/radar_fusion_core.c:441 | 기존 |
| Required | MISRA-C2012-10.3 | 더 좁은 타입으로 암묵적 대입 | monorepo/adas/radar_fusion/src/radar_fusion_output.c:69 | 기존 |
| Required | MISRA-C2012-17.7 | 함수 반환값을 사용하지 않음 | monorepo/adas/radar_fusion/src/radar_fusion_output.c:107 | deviation 검토 중 |
| Required | MISRA-C2012-17.7 | 함수 반환값을 사용하지 않음 | monorepo/adas/radar_fusion/src/radar_fusion_diag.c:883 | deviation 승인 |
| Required | MISRA-C2012-10.3 | 더 좁은 타입으로 암묵적 대입 | monorepo/adas/radar_fusion/src/radar_fusion_input.c:675 | deviation 승인 |
| Advisory | MISRA-C2012-11.5 | void 포인터를 객체 포인터로 변환 | monorepo/adas/radar_fusion/src/radar_fusion_core.c:450 | 기존 |
| Advisory | MISRA-C2012-12.1 | 연산자 우선순위가 괄호로 드러나지 않음 | monorepo/adas/radar_fusion/src/radar_fusion_diag.c:352 | 기존 |
| Advisory | MISRA-C2012-11.5 | void 포인터를 객체 포인터로 변환 | monorepo/adas/radar_fusion/src/radar_fusion_config.c:888 | 기존 |
| Advisory | MISRA-C2012-2.7 | 사용하지 않는 매개변수 | monorepo/adas/radar_fusion/src/radar_fusion_core.c:85 | 기존 |
| Advisory | MISRA-C2012-8.9 | 한 함수에서만 쓰는 객체가 파일 범위에 있음 | monorepo/adas/radar_fusion/src/radar_fusion_input.c:477 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/adas/radar_fusion/src/radar_fusion_config.c:929 | 기존 |
| Advisory | MISRA-C2012-12.1 | 연산자 우선순위가 괄호로 드러나지 않음 | monorepo/adas/radar_fusion/src/radar_fusion_output.c:156 | 기존 |
| Advisory | MISRA-C2012-8.9 | 한 함수에서만 쓰는 객체가 파일 범위에 있음 | monorepo/adas/radar_fusion/src/radar_fusion_core.c:167 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/adas/radar_fusion/src/radar_fusion_input.c:431 | 기존 |
| Advisory | MISRA-C2012-11.5 | void 포인터를 객체 포인터로 변환 | monorepo/adas/radar_fusion/src/radar_fusion_diag.c:681 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/adas/radar_fusion/src/radar_fusion_input.c:223 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/adas/radar_fusion/src/radar_fusion_config.c:771 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/adas/radar_fusion/src/radar_fusion_diag.c:833 | 기존 |
| Advisory | MISRA-C2012-12.1 | 연산자 우선순위가 괄호로 드러나지 않음 | monorepo/adas/radar_fusion/src/radar_fusion_output.c:619 | 기존 |
| Advisory | MISRA-C2012-8.9 | 한 함수에서만 쓰는 객체가 파일 범위에 있음 | monorepo/adas/radar_fusion/src/radar_fusion_output.c:62 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/adas/radar_fusion/src/radar_fusion_input.c:709 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/adas/radar_fusion/src/radar_fusion_config.c:958 | 기존 |
| Advisory | MISRA-C2012-2.7 | 사용하지 않는 매개변수 | monorepo/adas/radar_fusion/src/radar_fusion_config.c:79 | 기존 |
| Advisory | MISRA-C2012-11.5 | void 포인터를 객체 포인터로 변환 | monorepo/adas/radar_fusion/src/radar_fusion_config.c:843 | 기존 |
| Advisory | MISRA-C2012-8.9 | 한 함수에서만 쓰는 객체가 파일 범위에 있음 | monorepo/adas/radar_fusion/src/radar_fusion_config.c:200 | 기존 |
| Advisory | MISRA-C2012-11.5 | void 포인터를 객체 포인터로 변환 | monorepo/adas/radar_fusion/src/radar_fusion_diag.c:641 | 기존 |
| Advisory | MISRA-C2012-15.5 | 함수의 return이 여러 곳에 있음 | monorepo/adas/radar_fusion/src/radar_fusion_core.c:502 | 기존 |

## 단위테스트

| 전체 | 건너뜀 | 시간(초) |
|---|---|---|
| 296 | 0 | 138.3 |

## 실패한 테스트

| 테스트 | 타깃 | 내용 |
|---|---|---|
| 경계값 / 융합 거리 0 m | //adas/radar_fusion:test_core | expected FAULT, got VALID |
| 타임아웃 / 센서 2개 동시 지연 | //adas/radar_fusion:test_diag | expected 40 ms, got 57 ms |
| 타임아웃 / 레이더 단독 지연 | //adas/radar_fusion:test_diag | expected 40 ms, got 49 ms |

## 커버리지

| 파일 | 구문 | 분기 | MC/DC |
|---|---|---|---|
| monorepo/adas/radar_fusion/src/radar_fusion_core.c | 1347/1399 | 551/588 | 608/699 |
| monorepo/adas/radar_fusion/src/radar_fusion_input.c | 828/906 | 337/380 | 372/453 |
| monorepo/adas/radar_fusion/src/radar_fusion_output.c | 777/823 | 317/346 | 350/412 |
| monorepo/adas/radar_fusion/src/radar_fusion_config.c | 510/576 | 208/242 | 228/288 |
| monorepo/adas/radar_fusion/src/radar_fusion_diag.c | 370/412 | 150/173 | 165/206 |

## 이력

| 날짜 | Mandatory | Required | Advisory | 신규 | deviation 승인 | deviation 검토 중 | 테스트 | 실패 | 건너뜀 | 시간(초) | 구문 | 분기 | MC/DC |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-23 | 0 | 3 | 27 | 0 | 2 | 0 | 260 | 0 | 0 | 124.5 | 3755/4116 | 1542/1729 | 1681/2058 |
| 2026-11-24 | 0 | 3 | 26 | 0 | 2 | 0 | 262 | 0 | 0 | 125.0 | 3779/4116 | 1526/1729 | 1682/2058 |
| 2026-11-25 | 0 | 2 | 26 | 0 | 2 | 0 | 263 | 0 | 0 | 125.5 | 3780/4116 | 1528/1729 | 1676/2058 |
| 2026-11-26 | 0 | 2 | 25 | 0 | 2 | 0 | 264 | 1 | 0 | 126.0 | 3775/4116 | 1530/1729 | 1695/2058 |
| 2026-11-27 | 0 | 3 | 26 | 1 | 2 | 0 | 266 | 0 | 0 | 126.5 | 3759/4116 | 1536/1729 | 1689/2058 |
| 2026-11-28 | 0 | 4 | 25 | 1 | 2 | 0 | 267 | 0 | 0 | 127.0 | 3790/4116 | 1542/1729 | 1692/2058 |
| 2026-11-29 | 0 | 2 | 25 | 0 | 2 | 0 | 268 | 0 | 0 | 127.6 | 3765/4116 | 1533/1729 | 1681/2058 |
| 2026-11-30 | 0 | 3 | 25 | 1 | 2 | 0 | 270 | 0 | 0 | 128.1 | 3779/4116 | 1543/1729 | 1686/2058 |
| 2026-12-01 | 0 | 3 | 26 | 0 | 2 | 0 | 271 | 0 | 0 | 128.6 | 3780/4116 | 1540/1729 | 1687/2058 |
| 2026-12-02 | 0 | 3 | 26 | 0 | 2 | 0 | 272 | 0 | 0 | 129.1 | 3789/4116 | 1540/1729 | 1697/2058 |
| 2026-12-03 | 0 | 2 | 25 | 0 | 2 | 0 | 274 | 0 | 0 | 129.6 | 3796/4116 | 1548/1729 | 1697/2058 |
| 2026-12-04 | 0 | 2 | 25 | 0 | 2 | 0 | 275 | 0 | 0 | 130.1 | 3794/4116 | 1550/1729 | 1704/2058 |
| 2026-12-05 | 0 | 2 | 25 | 0 | 2 | 0 | 276 | 0 | 0 | 130.6 | 3794/4116 | 1551/1729 | 1698/2058 |
| 2026-12-06 | 0 | 3 | 24 | 1 | 2 | 0 | 278 | 0 | 0 | 131.1 | 3788/4116 | 1546/1729 | 1702/2058 |
| 2026-12-07 | 0 | 2 | 24 | 0 | 2 | 0 | 279 | 0 | 0 | 131.7 | 3804/4116 | 1545/1729 | 1697/2058 |
| 2026-12-08 | 0 | 3 | 24 | 1 | 2 | 0 | 280 | 0 | 0 | 132.2 | 3802/4116 | 1549/1729 | 1699/2058 |
| 2026-12-09 | 0 | 2 | 23 | 0 | 2 | 0 | 282 | 0 | 0 | 132.7 | 3812/4116 | 1552/1729 | 1707/2058 |
| 2026-12-10 | 0 | 3 | 24 | 1 | 2 | 1 | 283 | 0 | 0 | 133.2 | 3803/4116 | 1550/1729 | 1710/2058 |
| 2026-12-11 | 0 | 2 | 23 | 0 | 2 | 1 | 284 | 0 | 0 | 133.7 | 3815/4116 | 1551/1729 | 1706/2058 |
| 2026-12-12 | 0 | 2 | 23 | 0 | 2 | 1 | 285 | 0 | 0 | 134.2 | 3807/4116 | 1556/1729 | 1709/2058 |
| 2026-12-13 | 0 | 2 | 23 | 0 | 2 | 1 | 287 | 0 | 0 | 134.7 | 3814/4116 | 1557/1729 | 1713/2058 |
| 2026-12-14 | 0 | 2 | 23 | 0 | 2 | 1 | 288 | 0 | 0 | 135.2 | 3815/4116 | 1558/1729 | 1713/2058 |
| 2026-12-15 | 0 | 2 | 23 | 0 | 2 | 1 | 289 | 0 | 0 | 135.8 | 3818/4116 | 1556/1729 | 1713/2058 |
| 2026-12-16 | 0 | 2 | 23 | 0 | 2 | 1 | 291 | 0 | 0 | 136.3 | 3821/4116 | 1560/1729 | 1717/2058 |
| 2026-12-17 | 0 | 2 | 23 | 0 | 2 | 1 | 292 | 2 | 0 | 136.8 | 3826/4116 | 1559/1729 | 1717/2058 |
| 2026-12-18 | 0 | 2 | 22 | 0 | 2 | 1 | 293 | 2 | 0 | 137.3 | 3827/4116 | 1561/1729 | 1720/2058 |
| 2026-12-19 | 0 | 2 | 22 | 0 | 2 | 1 | 295 | 3 | 0 | 137.8 | 3829/4116 | 1562/1729 | 1721/2058 |
| 2026-12-20 | 1 | 4 | 22 | 2 | 2 | 1 | 296 | 3 | 0 | 138.3 | 3832/4116 | 1563/1729 | 1723/2058 |
