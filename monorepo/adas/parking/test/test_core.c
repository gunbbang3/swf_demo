// 주차 보조 샘플 단위테스트.
#include <assert.h>

int filter_echo(void);
int check_speed(void);

// @test 간섭 제거, TEST_PRK_003, SWRQ_PRK_003[fp.startswith('e97f0569')]
// @relation(SWRQ_PRK_003, scope=function, role=Verification)
void test_filter_echo(void) { assert(filter_echo() == 0); }

// @test 속도 조건, TEST_PRK_005, SWRQ_PRK_005[fp.startswith('3a6fbbe7')]
// @relation(SWRQ_PRK_005, scope=function, role=Verification)
void test_check_speed(void) { assert(check_speed() == 0); }
