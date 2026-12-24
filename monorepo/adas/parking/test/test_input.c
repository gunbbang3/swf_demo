// 주차 보조 샘플 단위테스트.
#include <assert.h>

int measure_distance(void);

// @test 거리 계산, TEST_PRK_001, SWRQ_PRK_001[fp.startswith('720e730e')]
// @relation(SWRQ_PRK_001, scope=function, role=Verification)
void test_measure_distance(void) { assert(measure_distance() == 0); }
