// Buildkite 파이프라인 샘플 단위테스트.
#include <assert.h>

int select_targets(void);
int fallback_all(void);

// @test 타깃 선택, TEST_BKT_001, SWRQ_BKT_001[fp.startswith('36495340')]
// @relation(SWRQ_BKT_001, scope=function, role=Verification)
void test_select_targets(void) { assert(select_targets() == 0); }

// @test 전체 실행, TEST_BKT_002, SWRQ_BKT_002[fp.startswith('41057393')]
// @relation(SWRQ_BKT_002, scope=function, role=Verification)
void test_fallback_all(void) { assert(fallback_all() == 0); }
