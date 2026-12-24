// 차선 유지 보조 샘플 단위테스트.
#include <assert.h>

int compute_offset(void);
int check_curvature(void);

// @test 이탈 거리, TEST_LKA_001, SWRQ_LKA_001[fp.startswith('eaf32cfe')]
// @relation(SWRQ_LKA_001, scope=function, role=Verification)
void test_compute_offset(void) { assert(compute_offset() == 0); }

// @test 곡률 조건, TEST_LKA_005, SWRQ_LKA_005[fp.startswith('90f2d51b')]
// @relation(SWRQ_LKA_005, scope=function, role=Verification)
void test_check_curvature(void) { assert(check_curvature() == 0); }

// @test 차선 폭 변화, TEST_LKA_008
void test_lane_width(void) { assert(1); }
