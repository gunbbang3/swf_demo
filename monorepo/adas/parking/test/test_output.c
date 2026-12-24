// 주차 보조 샘플 단위테스트.
#include <assert.h>

int request_stop(void);
int set_chime(void);

// @test 정지 요청, TEST_PRK_002, SWRQ_PRK_002[fp.startswith('1bd70c3d')]
void test_request_stop(void) { assert(request_stop() == 0); }

// @test 경고음, TEST_PRK_006, SWRQ_PRK_006[fp.startswith('ff44a8f9')]
void test_set_chime(void) { assert(set_chime() == 0); }
