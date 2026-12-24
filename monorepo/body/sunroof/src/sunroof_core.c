// 선루프 샘플 소스. 구현은 생략하고 추적성 표식만 보여준다.

// @impl 끼임 감지, IMPL_SRF_001, SWRQ_SRF_001[fp.startswith('3baaf8e7')]
// @relation(SWRQ_SRF_001, scope=function, role=Implementation)
int detect_pinch(void) { return 0; }

// @impl 우천 닫힘, IMPL_SRF_004, SWRQ_SRF_004[fp.startswith('28b547ce')]
// @relation(SWRQ_SRF_004, scope=function, role=Implementation)
int close_on_rain(void) { return 0; }
