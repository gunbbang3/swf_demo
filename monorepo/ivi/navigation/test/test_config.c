// 내비게이션 샘플 단위테스트.
#include <assert.h>

int update_map(void);

// @test 지도 갱신, TEST_NAV_003, SWRQ_NAV_003[fp.startswith('b916b4a4')]
// @relation(SWRQ_NAV_003, scope=function, role=Verification)
void test_update_map(void) { assert(update_map() == 0); }
