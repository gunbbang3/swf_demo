// 시트 메모리 샘플 단위테스트.
#include <assert.h>

int stop_on_load(void);

// @test 과부하 정지, TEST_SEA_003, SWRQ_SEA_005[fp.startswith('7d213d3c')]
// @relation(SWRQ_SEA_005, scope=function, role=Verification)
void test_stop_on_load(void) { assert(stop_on_load() == 0); }
