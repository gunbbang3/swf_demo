// 차량 로그 업로드 샘플 단위테스트.
#include <assert.h>

int upload_daily(void);
int resume_upload(void);

// @test 업로드 주기, TEST_LOG_001, SWRQ_LOG_001[fp.startswith('b51439a1')]
// @relation(SWRQ_LOG_001, scope=function, role=Verification)
void test_upload_daily(void) { assert(upload_daily() == 0); }

// @test 이어 보내기, TEST_LOG_002, SWRQ_LOG_002[fp.startswith('d88bf401')]
// @relation(SWRQ_LOG_002, scope=function, role=Verification)
void test_resume_upload(void) { assert(resume_upload() == 0); }
