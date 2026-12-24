// SBOM 생성 샘플 단위테스트.
#include <assert.h>

int flag_license(void);
int record_source(void);

// @test 라이선스 표시, TEST_SBM_002, SWRQ_SBM_002[fp.startswith('31363e55')]
// @relation(SWRQ_SBM_002, scope=function, role=Verification)
void test_flag_license(void) { assert(flag_license() == 0); }

// @test 출처 기록, TEST_SBM_003, SWRQ_SBM_003[fp.startswith('8913dce3')]
// @relation(SWRQ_SBM_003, scope=function, role=Verification)
void test_record_source(void) { assert(record_source() == 0); }
