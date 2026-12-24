// 차선 유지 보조 샘플 단위테스트.
#include <assert.h>

int detect_override(void);
int check_confidence(void);

// @test 운전자 개입, TEST_LKA_003, SWRQ_LKA_003[fp.startswith('42218eeb')]
// @relation(SWRQ_LKA_003, scope=function, role=Verification)
void test_detect_override(void) { assert(detect_override() == 0); }

// @test 신뢰도 저하, TEST_LKA_004, SWRQ_LKA_004[fp.startswith('98b12ae0')]
// @relation(SWRQ_LKA_004, scope=function, role=Verification)
void test_check_confidence(void) { assert(check_confidence() == 0); }
