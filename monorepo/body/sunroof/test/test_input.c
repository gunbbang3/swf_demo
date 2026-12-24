// 선루프 샘플 단위테스트.
#include <assert.h>

int check_power_mode(void);

// @test 전원 조건, TEST_SRF_003, SWRQ_SRF_003[fp.startswith('481deb52')]
// @relation(SWRQ_SRF_003, scope=function, role=Verification)
void test_check_power_mode(void) { assert(check_power_mode() == 0); }
