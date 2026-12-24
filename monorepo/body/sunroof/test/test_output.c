// 선루프 샘플 단위테스트.
#include <assert.h>

int reverse_open(void);

// @test 반전 이동, TEST_SRF_002, SWRQ_SRF_002[fp.startswith('de8c49b0')]
// @relation(SWRQ_SRF_002, scope=function, role=Verification)
void test_reverse_open(void) { assert(reverse_open() == 0); }
