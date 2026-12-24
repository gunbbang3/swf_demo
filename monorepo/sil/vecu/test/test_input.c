// vECU SIL 환경 샘플 단위테스트.
#include <assert.h>

int replay_can(void);

// @test 기록 재생, TEST_VEC_002, SWRQ_VEC_002[fp.startswith('b4c83e91')]
// @relation(SWRQ_VEC_002, scope=function, role=Verification)
void test_replay_can(void) { assert(replay_can() == 0); }
