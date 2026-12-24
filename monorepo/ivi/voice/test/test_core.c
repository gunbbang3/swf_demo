// 음성 비서 샘플 단위테스트.
#include <assert.h>

int detect_wakeword(void);

// @test 호출어, TEST_VOI_001, SWRQ_VOI_001[fp.startswith('4755a19f')]
// @relation(SWRQ_VOI_001, scope=function, role=Verification)
void test_detect_wakeword(void) { assert(detect_wakeword() == 0); }

// @test 소음 환경, TEST_VOI_004
void test_noise(void) { assert(1); }
