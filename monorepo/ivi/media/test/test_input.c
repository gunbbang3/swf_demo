// 미디어 · 블루투스 샘플 단위테스트.
#include <assert.h>

int handle_call(void);

// @test 통화 전환, TEST_MED_003, SWRQ_MED_004[fp.startswith('3f19ec70')]
// @relation(SWRQ_MED_004, scope=function, role=Verification)
void test_handle_call(void) { assert(handle_call() == 0); }
