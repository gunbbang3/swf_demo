// Buildkite 파이프라인 샘플 소스. 구현은 생략하고 추적성 표식만 보여준다.

// @impl 타깃 선택, IMPL_BKT_001, SWRQ_BKT_001[fp.startswith('36495340')]
// @relation(SWRQ_BKT_001, scope=function, role=Implementation)
int select_targets(void) { return 0; }

// @impl 전체 실행, IMPL_BKT_002, SWRQ_BKT_002[fp.startswith('41057393')]
// @relation(SWRQ_BKT_002, scope=function, role=Implementation)
int fallback_all(void) { return 0; }
