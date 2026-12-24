// 주차 보조 샘플 소스. 구현은 생략하고 추적성 표식만 보여준다.

// @impl 정지 요청, IMPL_PRK_002, SWRQ_PRK_002[fp.startswith('1bd70c3d')]
// @relation(SWRQ_PRK_002, scope=function, role=Implementation)
int request_stop(void) { return 0; }

// @impl 경고음, IMPL_PRK_006, SWRQ_PRK_006[fp.startswith('ff44a8f9')]
// @relation(SWRQ_PRK_006, scope=function, role=Implementation)
int set_chime(void) { return 0; }

// @impl 주차선 표시, IMPL_PRK_007, SWRQ_PRK_007[fp.startswith('65f4787e')]
// @relation(SWRQ_PRK_007, scope=function, role=Implementation)
int draw_lines(void) { return 0; }
