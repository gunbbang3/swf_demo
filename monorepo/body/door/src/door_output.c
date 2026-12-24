// 도어 모듈 샘플 소스. 구현은 생략하고 추적성 표식만 보여준다.

// @impl 모터 보호, IMPL_DOR_005, SWRQ_DOR_005[fp.startswith('2b4b5b8c')]
int stop_motor(void) { return 0; }

// @impl 상태 송신, IMPL_DOR_006, SWRQ_DOR_006[fp.startswith('35c64dc3')]
int publish_status(void) { return 0; }
