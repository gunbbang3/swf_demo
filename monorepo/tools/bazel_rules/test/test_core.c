// Bazel 규칙 · 툴체인 샘플 단위테스트.
#include <assert.h>

int register_toolchain(void);

// @test 재현 빌드, TEST_BZL_001, SWRQ_BZL_001[fp.startswith('22ade3f0')]
// @relation(SWRQ_BZL_001, scope=function, role=Verification)
void test_register_toolchain(void) { assert(register_toolchain() == 0); }
