// Bazel 규칙 · 툴체인 샘플 단위테스트.
#include <assert.h>

int check_copts(void);

// @test 옵션 검사, TEST_BZL_002, SWRQ_BZL_002[fp.startswith('c48f12d8')]
// @relation(SWRQ_BZL_002, scope=function, role=Verification)
void test_check_copts(void) { assert(check_copts() == 0); }
