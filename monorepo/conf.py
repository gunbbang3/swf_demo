"""추적성 문서의 Sphinx 설정. 나머지 설정은 ubproject.toml에 있다."""
project = "SW Factory 추적성"
language = "ko"
extensions = ["sphinx_needs", "sphinx_codelinks"]
exclude_patterns = ["_build"]
needs_from_toml = "ubproject.toml"
html_title = project
html_theme = "furo"

# 끊어진 링크와 요구사항이 바뀐 링크는 대시보드의 누락 관리에서 다룬다.
# 문법 오류나 겹친 ID 같은 나머지 경고는 빌드를 멈춘다(-W).
suppress_warnings = ["needs.link_outgoing", "needs.link_condition_failed"]
