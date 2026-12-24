// 내비게이션 샘플 단위테스트.
#include <assert.h>

int clear_history(void);

// @test 기록 삭제, TEST_NAV_004, SWRQ_NAV_005[fp.startswith('ef0db5ca')]
// @relation(SWRQ_NAV_005, scope=function, role=Verification)
void test_clear_history(void) { assert(clear_history() == 0); }
