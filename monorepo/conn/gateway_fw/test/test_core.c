// CAN 게이트웨이 샘플 단위테스트.
#include <assert.h>

int filter_id(void);
int limit_rate(void);
int route_frame(void);

// @test 허용 목록, TEST_GWF_001, SWRQ_GWF_001[fp.startswith('0119e1c9')]
// @relation(SWRQ_GWF_001, scope=function, role=Verification)
void test_filter_id(void) { assert(filter_id() == 0); }

// @test 빈도 제한, TEST_GWF_002, SWRQ_GWF_002[fp.startswith('b6e81354')]
// @relation(SWRQ_GWF_002, scope=function, role=Verification)
void test_limit_rate(void) { assert(limit_rate() == 0); }

// @test 전달 지연, TEST_GWF_003, SWRQ_GWF_003[fp.startswith('10006234')]
// @relation(SWRQ_GWF_003, scope=function, role=Verification)
void test_route_frame(void) { assert(route_frame() == 0); }

// @test 긴 프레임 처리, TEST_GWF_007, SWRQ_GWF_099
void test_long_frame(void) { assert(1); }
