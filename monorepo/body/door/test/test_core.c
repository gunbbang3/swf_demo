// 도어 모듈 샘플 단위테스트.
#include <assert.h>

int auto_lock(void);
int crash_unlock(void);

// @test 자동 잠금, TEST_DOR_001, SWRQ_DOR_001[fp.startswith('9ad8227b')]
// @relation(SWRQ_DOR_001, scope=function, role=Verification)
void test_auto_lock(void) { assert(auto_lock() == 0); }

// @test 충돌 시 해제, TEST_DOR_002, SWRQ_DOR_002[fp.startswith('9428f63d')]
// @relation(SWRQ_DOR_002, scope=function, role=Verification)
void test_crash_unlock(void) { assert(crash_unlock() == 0); }
