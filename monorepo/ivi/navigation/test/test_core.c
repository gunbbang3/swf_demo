// 내비게이션 샘플 단위테스트.
#include <assert.h>

int reroute(void);
int estimate_position(void);

// @test 재탐색, TEST_NAV_001, SWRQ_NAV_001[fp.startswith('12dead4b')]
// @relation(SWRQ_NAV_001, scope=function, role=Verification)
void test_reroute(void) { assert(reroute() == 0); }

// @test 위치 추정, TEST_NAV_002, SWRQ_NAV_002[fp.startswith('2857721c')]
// @relation(SWRQ_NAV_002, scope=function, role=Verification)
void test_estimate_position(void) { assert(estimate_position() == 0); }
