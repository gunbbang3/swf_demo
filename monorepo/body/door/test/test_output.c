// 도어 모듈 샘플 단위테스트.
#include <assert.h>

int stop_motor(void);
int publish_status(void);

// @test 모터 보호, TEST_DOR_004, SWRQ_DOR_005[fp.startswith('2b4b5b8c')]
// @relation(SWRQ_DOR_005, scope=function, role=Verification)
void test_stop_motor(void) { assert(stop_motor() == 0); }

// @test 상태 송신, TEST_DOR_005, SWRQ_DOR_006[fp.startswith('35c64dc3')]
// @relation(SWRQ_DOR_006, scope=function, role=Verification)
void test_publish_status(void) { assert(publish_status() == 0); }
