// CAN 게이트웨이 샘플 단위테스트.
#include <assert.h>

int log_blocked(void);
int recover_bus(void);

// @test 차단 기록, TEST_GWF_004, SWRQ_GWF_004[fp.startswith('2e24d114')]
// @relation(SWRQ_GWF_004, scope=function, role=Verification)
void test_log_blocked(void) { assert(log_blocked() == 0); }

// @test 버스 복구, TEST_GWF_006, SWRQ_GWF_007[fp.startswith('79f1e9c2')]
// @relation(SWRQ_GWF_007, scope=function, role=Verification)
void test_recover_bus(void) { assert(recover_bus() == 0); }
