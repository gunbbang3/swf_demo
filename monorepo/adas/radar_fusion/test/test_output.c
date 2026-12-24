// 전방 레이더 융합 샘플 단위테스트.
#include <assert.h>

int publish_objects(void);

// @test 출력 형식, TEST_RDF_006, SWRQ_RDF_007[fp.startswith('4f5f23d1')]
// @relation(SWRQ_RDF_007, scope=function, role=Verification)
void test_publish_objects(void) { assert(publish_objects() == 0); }
