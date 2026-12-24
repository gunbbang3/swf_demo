// 추적성 검사 샘플 단위테스트.
#include <assert.h>

int collect_tags(void);
int check_links(void);

// @test 태그 수집, TEST_TRC_001, SWRQ_TRC_001[fp.startswith('3bfc6bcb')]
// @relation(SWRQ_TRC_001, scope=function, role=Verification)
void test_collect_tags(void) { assert(collect_tags() == 0); }

// @test 링크 검사, TEST_TRC_002, SWRQ_TRC_002[fp.startswith('694e6e86')]
// @relation(SWRQ_TRC_002, scope=function, role=Verification)
void test_check_links(void) { assert(check_links() == 0); }
