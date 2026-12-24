// SBOM 생성 샘플 단위테스트.
#include <assert.h>

int write_sbom(void);

// @test SBOM 형식, TEST_SBM_001, SWRQ_SBM_001[fp.startswith('159c6629')]
// @relation(SWRQ_SBM_001, scope=function, role=Verification)
void test_write_sbom(void) { assert(write_sbom() == 0); }
