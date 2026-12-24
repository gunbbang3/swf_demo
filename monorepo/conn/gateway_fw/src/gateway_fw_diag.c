// CAN 게이트웨이 샘플 소스. 구현은 생략하고 추적성 표식만 보여준다.

// @impl 차단 기록, IMPL_GWF_004, SWRQ_GWF_004[fp.startswith('2e24d114')]
// @relation(SWRQ_GWF_004, scope=function, role=Implementation)
int log_blocked(void) { return 0; }

// @impl 버스 복구, IMPL_GWF_007, SWRQ_GWF_007[fp.startswith('79f1e9c2')]
// @relation(SWRQ_GWF_007, scope=function, role=Implementation)
int recover_bus(void) { return 0; }
