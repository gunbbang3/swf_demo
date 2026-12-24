// 미디어 · 블루투스 샘플 단위테스트.
#include <assert.h>

int store_devices(void);

// @test 기기 목록, TEST_MED_001, SWRQ_MED_001[fp.startswith('80a0ac00')]
// @relation(SWRQ_MED_001, scope=function, role=Verification)
void test_store_devices(void) { assert(store_devices() == 0); }
