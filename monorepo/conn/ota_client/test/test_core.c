// OTA 클라이언트 샘플 단위테스트.
#include <assert.h>

int verify_signature(void);
int rollback(void);

// @test 서명 검증, TEST_OTA_001, SWRQ_OTA_001[fp.startswith('99c52ad2')]
// @relation(SWRQ_OTA_001, scope=function, role=Verification)
void test_verify_signature(void) { assert(verify_signature() == 0); }

// @test 롤백, TEST_OTA_004, SWRQ_OTA_004[fp.startswith('7293f103')]
// @relation(SWRQ_OTA_004, scope=function, role=Verification)
void test_rollback(void) { assert(rollback() == 0); }
