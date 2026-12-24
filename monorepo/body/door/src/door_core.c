// 도어 모듈 샘플 소스. 구현은 생략하고 추적성 표식만 보여준다.

// @impl 자동 잠금, IMPL_DOR_001, SWRQ_DOR_001[fp.startswith('9ad8227b')]
// @relation(SWRQ_DOR_001, scope=function, role=Implementation)
int auto_lock(void) { return 0; }

// @impl 충돌 시 해제, IMPL_DOR_002, SWRQ_DOR_002[fp.startswith('9428f63d')]
// @relation(SWRQ_DOR_002, scope=function, role=Implementation)
int crash_unlock(void) { return 0; }

// @impl 대기 전류, IMPL_DOR_004, SWRQ_DOR_004[fp.startswith('845023c6')]
// @relation(SWRQ_DOR_004, scope=function, role=Implementation)
int enter_sleep(void) { return 0; }
