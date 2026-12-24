// OTA 클라이언트 샘플 단위테스트.
#include <assert.h>

int check_parked(void);

// @test 설치 조건, TEST_OTA_005, SWRQ_OTA_005[fp.startswith('bd1206f6')]
// @relation(SWRQ_OTA_005, scope=function, role=Verification)
void test_check_parked(void) { assert(check_parked() == 0); }
