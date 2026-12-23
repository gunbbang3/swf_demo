---
module: //ivi/voice
---

# 음성 비서

## 요구사항

| ID | 내용 | ASIL | 상태 |
|---|---|---|---|
| SWR-VOI-001 | 호출어를 한국어, 영어, 독일어로 인식한다 | QM | 승인 |
| SWR-VOI-002 | 호출어를 듣기 전에는 음성을 저장하지 않는다 | QM | 승인 |
| SWR-VOI-003 | 네트워크가 없으면 차량 제어 명령만 처리한다 | QM | 승인 |
| SWR-VOI-004 | 인식 결과를 1.5초 안에 보여준다 | QM | 승인 |

## 코드

| 위치 | 요구사항 |
|---|---|
| monorepo/ivi/voice/src/voice_core.c:detect_wakeword | SWR-VOI-001@693df9ae |
| monorepo/ivi/voice/src/voice_input.c:gate_audio | SWR-VOI-002@4f2030e0 |
| monorepo/ivi/voice/src/voice_core.c:run_offline | SWR-VOI-003@70b725d1 |
| monorepo/ivi/voice/src/voice_output.c:show_result | SWR-VOI-004@d1c19a8a |

## 단위테스트

| 타깃 | 테스트 | 요구사항 |
|---|---|---|
| //ivi/voice:test_core | 호출어 | SWR-VOI-001@693df9ae |
| //ivi/voice:test_input | 음성 차단 | SWR-VOI-002@4f2030e0 |
| //ivi/voice:test_output | 응답 시간 | SWR-VOI-004@d1c19a8a |
| //ivi/voice:test_core | 소음 환경 |  |

## 조치

등록된 조치가 없습니다.

## 이력

| 날짜 | 요구사항 | 추적 완료 | 누락 |
|---|---|---|---|
| 2026-10-05 | 4 | 2 | 3 |
| 2026-10-12 | 4 | 2 | 3 |
| 2026-10-19 | 4 | 2 | 3 |
| 2026-10-26 | 4 | 3 | 2 |
| 2026-11-02 | 4 | 4 | 1 |
| 2026-11-09 | 4 | 3 | 2 |
| 2026-11-16 | 4 | 2 | 3 |
| 2026-11-23 | 4 | 1 | 4 |
| 2026-11-30 | 4 | 1 | 4 |
| 2026-12-07 | 4 | 2 | 3 |
| 2026-12-14 | 4 | 2 | 3 |
