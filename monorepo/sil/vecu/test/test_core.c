// vECU SIL 환경 샘플 단위테스트.
#include <assert.h>

int run_scheduler(void);

// @test 태스크 주기, TEST_VEC_001, SWRQ_VEC_001[fp.startswith('61826109')]
// @relation(SWRQ_VEC_001, scope=function, role=Verification)
void test_run_scheduler(void) { assert(run_scheduler() == 0); }
