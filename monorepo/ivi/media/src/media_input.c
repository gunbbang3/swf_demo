// 미디어 · 블루투스 샘플 소스. 구현은 생략하고 추적성 표식만 보여준다.

// @impl 곡 정보 표시, IMPL_MED_002, SWRQ_MED_002[fp.startswith('391d40d4')]
// @relation(SWRQ_MED_002, scope=function, role=Implementation)
int read_metadata(void) { return 0; }

// @impl 통화 전환, IMPL_MED_004, SWRQ_MED_004[fp.startswith('3f19ec70')]
// @relation(SWRQ_MED_004, scope=function, role=Implementation)
int handle_call(void) { return 0; }

int parse_avrcp_ext(void) { return 0; }
