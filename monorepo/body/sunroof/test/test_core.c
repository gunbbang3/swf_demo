// 선루프 샘플 단위테스트.
#include <assert.h>

int detect_pinch(void);
int close_on_rain(void);

// @test 끼임 감지, TEST_SRF_001, SWRQ_SRF_001[fp.startswith('3baaf8e7')]
// @relation(SWRQ_SRF_001, scope=function, role=Verification)
void test_detect_pinch(void) { assert(detect_pinch() == 0); }

// @test 우천 닫힘, TEST_SRF_004, SWRQ_SRF_004[fp.startswith('28b547ce')]
// @relation(SWRQ_SRF_004, scope=function, role=Verification)
void test_close_on_rain(void) { assert(close_on_rain() == 0); }
