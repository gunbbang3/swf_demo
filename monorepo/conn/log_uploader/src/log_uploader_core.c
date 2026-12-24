// 차량 로그 업로드 샘플 소스. 구현은 생략하고 추적성 표식만 보여준다.

// @impl 업로드 주기, IMPL_LOG_001, SWRQ_LOG_001[fp.startswith('b51439a1')]
// @relation(SWRQ_LOG_001, scope=function, role=Implementation)
int upload_daily(void) { return 0; }

// @impl 이어 보내기, IMPL_LOG_002, SWRQ_LOG_002[fp.startswith('d88bf401')]
// @relation(SWRQ_LOG_002, scope=function, role=Implementation)
int resume_upload(void) { return 0; }

// @impl 개인정보 제거, IMPL_LOG_003, SWRQ_LOG_003[fp.startswith('5c9a8f10')]
// @relation(SWRQ_LOG_003, scope=function, role=Implementation)
int mask_personal(void) { return 0; }
