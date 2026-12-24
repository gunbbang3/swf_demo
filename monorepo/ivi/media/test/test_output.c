// 미디어 · 블루투스 샘플 단위테스트.
#include <assert.h>

int duck_volume(void);

// @test 음량 제어, TEST_MED_002, SWRQ_MED_003[fp.startswith('cb648c28')]
// @relation(SWRQ_MED_003, scope=function, role=Verification)
void test_duck_volume(void) { assert(duck_volume() == 0); }
