// 차선 유지 보조 샘플 단위테스트.
#include <assert.h>

int monitor_torque(void);

// @test 토크 감시, TEST_LKA_006, SWRQ_LKA_006[fp.startswith('ce352445')]
// @relation(SWRQ_LKA_006, scope=function, role=Verification)
void test_monitor_torque(void) { assert(monitor_torque() == 0); }
