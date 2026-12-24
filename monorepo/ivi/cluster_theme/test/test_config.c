// 클러스터 테마 샘플 단위테스트.
#include <assert.h>

int save_theme(void);

// @test 설정 유지, TEST_CTH_003, SWRQ_CTH_004[fp.startswith('3e62f6d9')]
// @relation(SWRQ_CTH_004, scope=function, role=Verification)
void test_save_theme(void) { assert(save_theme() == 0); }
