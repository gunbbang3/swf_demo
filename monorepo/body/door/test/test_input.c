// 도어 모듈 샘플 단위테스트.
#include <assert.h>

int check_child_lock(void);

// @test 어린이 잠금, TEST_DOR_003, SWRQ_DOR_003[fp.startswith('7e0b3981')]
// @relation(SWRQ_DOR_003, scope=function, role=Verification)
void test_check_child_lock(void) { assert(check_child_lock() == 0); }
