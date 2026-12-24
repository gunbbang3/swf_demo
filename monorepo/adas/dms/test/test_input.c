// 운전자 모니터링 샘플 단위테스트.
#include <assert.h>

int check_occlusion(void);

// @test 카메라 가림, TEST_DMS_003, SWRQ_DMS_003[fp.startswith('e602e952')]
// @relation(SWRQ_DMS_003, scope=function, role=Verification)
void test_check_occlusion(void) { assert(check_occlusion() == 0); }
