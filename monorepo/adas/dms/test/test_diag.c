// 운전자 모니터링 샘플 단위테스트.
#include <assert.h>

int store_events(void);

// @test 이벤트 보관, TEST_DMS_004, SWRQ_DMS_006[fp.startswith('19e3cb65')]
// @relation(SWRQ_DMS_006, scope=function, role=Verification)
void test_store_events(void) { assert(store_events() == 0); }
