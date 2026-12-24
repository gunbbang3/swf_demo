// 운전자 모니터링 샘플 소스. 구현은 생략하고 추적성 표식만 보여준다.

// @impl 졸음 판정, IMPL_DMS_001, SWRQ_DMS_001[fp.startswith('11cade63')]
// @relation(SWRQ_DMS_001, scope=function, role=Implementation)
int estimate_drowsiness(void) { return 0; }

// @impl 시선 이탈, IMPL_DMS_002, SWRQ_DMS_002[fp.startswith('f366dfb4')]
// @relation(SWRQ_DMS_002, scope=function, role=Implementation)
int detect_distraction(void) { return 0; }

// @impl 머리 방향 판정, IMPL_DMS_004, SWRQ_DMS_004[fp.startswith('7c69a548')]
// @relation(SWRQ_DMS_004, scope=function, role=Implementation)
int estimate_head_pose(void) { return 0; }
