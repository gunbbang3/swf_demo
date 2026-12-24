// Bazel 규칙 · 툴체인 샘플 단위테스트.
#include <assert.h>

int check_tags(void);

// @test 태그 검사, TEST_BZL_003, SWRQ_BZL_003[fp.startswith('098ba83f')]
// @relation(SWRQ_BZL_003, scope=function, role=Verification)
void test_check_tags(void) { assert(check_tags() == 0); }
