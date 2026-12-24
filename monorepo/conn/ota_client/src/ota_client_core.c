// OTA 클라이언트 샘플 소스. 구현은 생략하고 추적성 표식만 보여준다.

// @impl 서명 검증, IMPL_OTA_001, SWRQ_OTA_001[fp.startswith('99c52ad2')]
// @relation(SWRQ_OTA_001, scope=function, role=Implementation)
int verify_signature(void) { return 0; }

// @impl 롤백, IMPL_OTA_004, SWRQ_OTA_004[fp.startswith('7293f103')]
// @relation(SWRQ_OTA_004, scope=function, role=Implementation)
int rollback(void) { return 0; }

// @impl 전체 이미지 확인, IMPL_OTA_006, SWRQ_OTA_006[fp.startswith('3098e51c')]
// @relation(SWRQ_OTA_006, scope=function, role=Implementation)
int verify_image(void) { return 0; }
