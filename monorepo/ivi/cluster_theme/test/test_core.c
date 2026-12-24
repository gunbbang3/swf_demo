// 클러스터 테마 샘플 단위테스트.
#include <assert.h>

int apply_theme(void);
int keep_telltale(void);

// @test 테마 전환, TEST_CTH_001, SWRQ_CTH_001[fp.startswith('e8bfe869')]
// @relation(SWRQ_CTH_001, scope=function, role=Verification)
void test_apply_theme(void) { assert(apply_theme() == 0); }

// @test 경고등 색, TEST_CTH_002, SWRQ_CTH_002[fp.startswith('8b043130')]
// @relation(SWRQ_CTH_002, scope=function, role=Verification)
void test_keep_telltale(void) { assert(keep_telltale() == 0); }
