// SBOM 생성 샘플 소스. 구현은 생략하고 추적성 표식만 보여준다.

// @impl 라이선스 표시, IMPL_SBM_002, SWRQ_SBM_002[fp.startswith('31363e55')]
// @relation(SWRQ_SBM_002, scope=function, role=Implementation)
int flag_license(void) { return 0; }

// @impl 출처 기록, IMPL_SBM_003, SWRQ_SBM_003[fp.startswith('8913dce3')]
// @relation(SWRQ_SBM_003, scope=function, role=Implementation)
int record_source(void) { return 0; }
