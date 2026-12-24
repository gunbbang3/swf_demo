// 추적성 검사 샘플 단위테스트.
#include <assert.h>

int post_review(void);

// @test 리뷰 댓글, TEST_TRC_003, SWRQ_TRC_004[fp.startswith('a6177111')]
// @relation(SWRQ_TRC_004, scope=function, role=Verification)
void test_post_review(void) { assert(post_review() == 0); }
