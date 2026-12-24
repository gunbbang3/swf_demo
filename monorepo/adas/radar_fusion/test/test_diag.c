// 전방 레이더 융합 샘플 단위테스트.
#include <assert.h>

int monitor_timeout(void);
int store_dtc(void);

// @test 타임아웃, TEST_RDF_003, SWRQ_RDF_003[fp.startswith('2e0476a6')]
// @relation(SWRQ_RDF_003, scope=function, role=Verification)
void test_monitor_timeout(void) { assert(monitor_timeout() == 0); }

// @test 진단 코드 저장, TEST_RDF_007, SWRQ_RDF_008[fp.startswith('4a7f0eca')]
// @relation(SWRQ_RDF_008, scope=function, role=Verification)
void test_store_dtc(void) { assert(store_dtc() == 0); }
