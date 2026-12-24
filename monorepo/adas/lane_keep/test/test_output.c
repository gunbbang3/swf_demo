// 차선 유지 보조 샘플 단위테스트.
#include <assert.h>

int limit_torque(void);
int publish_state(void);

// @test 토크 제한, TEST_LKA_002, SWRQ_LKA_002[fp.startswith('a82e7535')]
// @relation(SWRQ_LKA_002, scope=function, role=Verification)
void test_limit_torque(void) { assert(limit_torque() == 0); }

// @test 상태 알림, TEST_LKA_007, SWRQ_LKA_007[fp.startswith('91d9c007')]
// @relation(SWRQ_LKA_007, scope=function, role=Verification)
void test_publish_state(void) { assert(publish_state() == 0); }
