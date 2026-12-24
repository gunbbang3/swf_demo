// OTA 클라이언트 샘플 단위테스트.
#include <assert.h>

int retry_download(void);

// @test 재시도, TEST_OTA_002, SWRQ_OTA_002[fp.startswith('b9201204')]
// @relation(SWRQ_OTA_002, scope=function, role=Verification)
void test_retry_download(void) { assert(retry_download() == 0); }
