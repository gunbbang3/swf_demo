// 차선 유지 보조 샘플 소스. 구현은 생략하고 추적성 표식만 보여준다.

// @impl 토크 제한, IMPL_LKA_002, SWRQ_LKA_002[fp.startswith('a82e7535')]
// @relation(SWRQ_LKA_002, scope=function, role=Implementation)
int limit_torque(void) { return 0; }

// @impl 상태 알림, IMPL_LKA_007, SWRQ_LKA_007[fp.startswith('91d9c007')]
// @relation(SWRQ_LKA_007, scope=function, role=Implementation)
int publish_state(void) { return 0; }
