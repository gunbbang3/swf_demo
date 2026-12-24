// CAN 게이트웨이 샘플 소스. 구현은 생략하고 추적성 표식만 보여준다.

// @impl 규칙 서명 검사, IMPL_GWF_005, SWRQ_GWF_005[fp.startswith('87a8c132')]
// @relation(SWRQ_GWF_005, scope=function, role=Implementation)
int verify_rules(void) { return 0; }

// @impl 세션 확인, IMPL_GWF_006, SWRQ_GWF_006[fp.startswith('a2069e38')]
// @relation(SWRQ_GWF_006, scope=function, role=Implementation)
int check_session(void) { return 0; }
