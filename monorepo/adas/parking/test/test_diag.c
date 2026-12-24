// 주차 보조 샘플 단위테스트.
#include <assert.h>

int mark_unavailable(void);

// @test 센서 고장, TEST_PRK_004, SWRQ_PRK_004[fp.startswith('5f09f4c7')]
// @relation(SWRQ_PRK_004, scope=function, role=Verification)
void test_mark_unavailable(void) { assert(mark_unavailable() == 0); }
