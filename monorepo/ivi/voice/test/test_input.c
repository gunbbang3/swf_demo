// 음성 비서 샘플 단위테스트.
#include <assert.h>

int gate_audio(void);

// @test 음성 차단, TEST_VOI_002, SWRQ_VOI_002[fp.startswith('0b40d655')]
// @relation(SWRQ_VOI_002, scope=function, role=Verification)
void test_gate_audio(void) { assert(gate_audio() == 0); }
