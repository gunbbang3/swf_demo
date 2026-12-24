// 차선 유지 보조 샘플 소스. 구현은 생략하고 추적성 표식만 보여준다.

// @impl 운전자 개입, IMPL_LKA_003, SWRQ_LKA_003[fp.startswith('42218eeb')]
// @relation(SWRQ_LKA_003, scope=function, role=Implementation)
int detect_override(void) { return 0; }

// @impl 신뢰도 저하, IMPL_LKA_004, SWRQ_LKA_004[fp.startswith('98b12ae0')]
// @relation(SWRQ_LKA_004, scope=function, role=Implementation)
int check_confidence(void) { return 0; }

// @impl 입력 순번 검사, IMPL_LKA_008, SWRQ_LKA_008[fp.startswith('070062bc')]
// @relation(SWRQ_LKA_008, scope=function, role=Implementation)
int check_sequence(void) { return 0; }
