// CAN 게이트웨이 샘플 소스. 구현은 생략하고 추적성 표식만 보여준다.

// @impl 허용 목록, IMPL_GWF_001, SWRQ_GWF_001[fp.startswith('0119e1c9')]
int filter_id(void) { return 0; }

// @impl 빈도 제한, IMPL_GWF_002, SWRQ_GWF_002[fp.startswith('b6e81354')]
int limit_rate(void) { return 0; }

// @impl 전달 지연, IMPL_GWF_003, SWRQ_GWF_003[fp.startswith('10006234')]
int route_frame(void) { return 0; }
