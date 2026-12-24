// OTA 클라이언트 샘플 소스. 구현은 생략하고 추적성 표식만 보여준다.

// @impl 전원 차단 후 이어서 설치, IMPL_OTA_003, SWRQ_OTA_003[fp.startswith('770a3278')]
// @relation(SWRQ_OTA_003, scope=function, role=Implementation)
int resume_install(void) { return 0; }

// @impl 결과 보고, IMPL_OTA_007, SWRQ_OTA_007[fp.startswith('b40b9c70')]
// @relation(SWRQ_OTA_007, scope=function, role=Implementation)
int report_result(void) { return 0; }
