// Bazel 규칙 · 툴체인 샘플 소스. 구현은 생략하고 추적성 표식만 보여준다.

// @impl 재현 빌드, IMPL_BZL_001, SWRQ_BZL_001[fp.startswith('22ade3f0')]
int register_toolchain(void) { return 0; }

// @impl 캐시 장애 대체, IMPL_BZL_004, SWRQ_BZL_004[fp.startswith('ac54219a')]
int fallback_cache(void) { return 0; }
