// 전방 레이더 융합 샘플 단위테스트.
#include <assert.h>

int fuse_tracks(void);
int check_range(void);
int filter_velocity(void);

// @test 융합 주기, TEST_RDF_001, SWRQ_RDF_001[fp.startswith('92e029af')]
// @relation(SWRQ_RDF_001, scope=function, role=Verification)
void test_fuse_tracks(void) { assert(fuse_tracks() == 0); }

// @test 경계값, TEST_RDF_002, SWRQ_RDF_002[fp.startswith('361886ef')]
// @relation(SWRQ_RDF_002, scope=function, role=Verification)
void test_check_range(void) { assert(check_range() == 0); }

// @test 속도 필터, TEST_RDF_004, SWRQ_RDF_005[fp.startswith('dc6831e1')]
// @relation(SWRQ_RDF_005, scope=function, role=Verification)
void test_filter_velocity(void) { assert(filter_velocity() == 0); }
