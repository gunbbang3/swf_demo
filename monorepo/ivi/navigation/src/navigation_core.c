// 내비게이션 샘플 소스. 구현은 생략하고 추적성 표식만 보여준다.

// @impl 재탐색, IMPL_NAV_001, SWRQ_NAV_001[fp.startswith('12dead4b')]
// @relation(SWRQ_NAV_001, scope=function, role=Implementation)
int reroute(void) { return 0; }

// @impl 위치 추정, IMPL_NAV_002, SWRQ_NAV_002[fp.startswith('2857721c')]
// @relation(SWRQ_NAV_002, scope=function, role=Implementation)
int estimate_position(void) { return 0; }

// @impl 평균 속도 대체, IMPL_NAV_004, SWRQ_NAV_004[fp.startswith('5dec8065')]
// @relation(SWRQ_NAV_004, scope=function, role=Implementation)
int fallback_speed(void) { return 0; }
