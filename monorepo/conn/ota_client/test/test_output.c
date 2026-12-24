// OTA 클라이언트 샘플 단위테스트.
#include <assert.h>

int resume_install(void);
int report_result(void);

// @test 오류 복구, TEST_OTA_003, SWRQ_OTA_003[fp.startswith('770a3278')]
// @relation(SWRQ_OTA_003, scope=function, role=Verification)
void test_resume_install(void) { assert(resume_install() == 0); }

// @test 결과 보고, TEST_OTA_006, SWRQ_OTA_007[fp.startswith('b40b9c70')]
// @relation(SWRQ_OTA_007, scope=function, role=Verification)
void test_report_result(void) { assert(report_result() == 0); }
