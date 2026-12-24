// 차량 로그 업로드 샘플 단위테스트.
#include <assert.h>

int trim_storage(void);

// @test 공간 정리, TEST_LOG_003, SWRQ_LOG_004[fp.startswith('bae404cb')]
// @relation(SWRQ_LOG_004, scope=function, role=Verification)
void test_trim_storage(void) { assert(trim_storage() == 0); }
