// 전방 레이더 융합 샘플 소스. 구현은 생략하고 추적성 표식만 보여준다.

// @impl 레이더 입력 끊김 처리, IMPL_RDF_003, SWRQ_RDF_003[fp.startswith('2e0476a6')]
int monitor_timeout(void) { return 0; }

// @impl 성능 저하 알림, IMPL_RDF_004, SWRQ_RDF_004[fp.startswith('f892d068')]
int report_degraded(void) { return 0; }

// @impl 진단 코드 저장, IMPL_RDF_008, SWRQ_RDF_008[fp.startswith('4a7f0eca')]
int store_dtc(void) { return 0; }
