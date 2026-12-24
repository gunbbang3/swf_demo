// 시트 메모리 샘플 단위테스트.
#include <assert.h>

int save_profile(void);
int recall_profile(void);

// @test 프로필 저장, TEST_SEA_001, SWRQ_SEA_001[fp.startswith('4c8fbda6')]
// @relation(SWRQ_SEA_001, scope=function, role=Verification)
void test_save_profile(void) { assert(save_profile() == 0); }

// @test 프로필 불러오기, TEST_SEA_002, SWRQ_SEA_002[fp.startswith('04cb4ecb')]
// @relation(SWRQ_SEA_002, scope=function, role=Verification)
void test_recall_profile(void) { assert(recall_profile() == 0); }
