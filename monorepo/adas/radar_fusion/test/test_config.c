// 전방 레이더 융합 샘플 단위테스트.
#include <assert.h>

int check_alignment(void);

// @test 보정값 검사, TEST_RDF_005, SWRQ_RDF_006[fp.startswith('d9af25dc')]
// @relation(SWRQ_RDF_006, scope=function, role=Verification)
void test_check_alignment(void) { assert(check_alignment() == 0); }
