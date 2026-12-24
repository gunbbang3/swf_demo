// 운전자 모니터링 샘플 단위테스트.
#include <assert.h>

int estimate_drowsiness(void);
int detect_distraction(void);

// @test 졸음 판정, TEST_DMS_001, SWRQ_DMS_001[fp.startswith('11cade63')]
// @relation(SWRQ_DMS_001, scope=function, role=Verification)
void test_estimate_drowsiness(void) { assert(estimate_drowsiness() == 0); }

// @test 시선 이탈, TEST_DMS_002, SWRQ_DMS_002[fp.startswith('f366dfb4')]
// @relation(SWRQ_DMS_002, scope=function, role=Verification)
void test_detect_distraction(void) { assert(detect_distraction() == 0); }
