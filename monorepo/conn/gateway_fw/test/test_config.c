// CAN 게이트웨이 샘플 단위테스트.
#include <assert.h>

int check_session(void);

// @test 세션 확인, TEST_GWF_005, SWRQ_GWF_006[fp.startswith('a2069e38')]
// @relation(SWRQ_GWF_006, scope=function, role=Verification)
void test_check_session(void) { assert(check_session() == 0); }
