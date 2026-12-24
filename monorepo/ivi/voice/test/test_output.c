// 음성 비서 샘플 단위테스트.
#include <assert.h>

int show_result(void);

// @test 응답 시간, TEST_VOI_003, SWRQ_VOI_004[fp.startswith('4e2408ad')]
// @relation(SWRQ_VOI_004, scope=function, role=Verification)
void test_show_result(void) { assert(show_result() == 0); }
