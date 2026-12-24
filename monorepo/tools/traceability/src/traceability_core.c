// 추적성 검사 샘플 소스. 구현은 생략하고 추적성 표식만 보여준다.

// @impl 태그 수집, IMPL_TRC_001, SWRQ_TRC_001[fp.startswith('3bfc6bcb')]
// @relation(SWRQ_TRC_001, scope=function, role=Implementation)
int collect_tags(void) { return 0; }

// @impl 링크 검사, IMPL_TRC_002, SWRQ_TRC_002[fp.startswith('694e6e86')]
// @relation(SWRQ_TRC_002, scope=function, role=Implementation)
int check_links(void) { return 0; }

// @impl 변경 알림, IMPL_TRC_003, SWRQ_TRC_003[fp.startswith('b8e1883e')]
// @relation(SWRQ_TRC_003, scope=function, role=Implementation)
int check_version(void) { return 0; }
