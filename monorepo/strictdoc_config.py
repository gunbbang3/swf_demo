"""StrictDoc 설정. 실행 방법과 형식은 traceability/README.md에 있다."""
import json
from pathlib import Path

from strictdoc.api import ProjectConfig, SDocDocumentIterator, StrictDocPlugin, TraceabilityIndex

HERE = Path(__file__).resolve().parent


class LinkExport(StrictDocPlugin):
    """StrictDoc이 찾은 요구사항과 함수, 둘 사이의 연결을 JSON으로 남긴다.

    StrictDoc의 JSON 내보내기에는 소스 표식으로 만든 연결이 들어 있지 않아서 따로 뽑는다.
    화면 데이터는 scripts/collect_sdoc.py가 이 파일로 만든다.
    """

    def traceability_index_build_finished(self, traceability_index: TraceabilityIndex) -> None:
        nodes = []
        for document in traceability_index.document_tree.document_list:
            page = document.meta.get_html_doc_link()
            for node, _ in SDocDocumentIterator(document).all_content(print_fragments=False):
                if node.node_type not in ("REQUIREMENT", "ACTION"):
                    continue
                fields = {name: field[0].get_text_value() for name, field in node.ordered_fields_lookup.items()}
                parents = [p.reserved_uid for p in traceability_index.get_parent_requirements(node)]
                nodes.append({"type": node.node_type, "file": document.meta.input_doc_rel_path.relative_path_posix,
                              "page": page, "parents": parents, **fields})

        functions = []
        files = traceability_index.get_file_traceability_index()
        for path, info in files.map_paths_to_source_file_traceability_info.items():
            markers = [m for ms in info.ng_map_reqs_to_markers.values() for m in ms]
            for fn in info.functions:
                if not fn.is_definition():
                    continue
                own = {(uid, m.role) for m in markers if m.ng_range_line_end == fn.line_end for uid in m.reqs}
                functions.append({"file": path, "name": fn.display_name, "line": fn.line_begin, "end": fn.line_end,
                                  "public": fn.is_public(), "links": sorted(own, key=str)})

        out = HERE / "_build" / "strictdoc-links.json"
        out.parent.mkdir(exist_ok=True)
        out.write_text(json.dumps({"nodes": nodes, "functions": functions}, ensure_ascii=False, indent=1), encoding="utf-8")


def create_config() -> ProjectConfig:
    return ProjectConfig(
        project_title="SW Factory 추적성",
        dir_for_sdoc_cache=str(HERE / "_build" / "strictdoc-cache"),
        grammars={"@swreq": "requirements.sgra"},
        source_root_path=str(HERE),
        include_doc_paths=["/requirements.sgra", "/**/docs/*.sdoc"],
        include_source_paths=["/**/src/*.c", "/**/src/*.cpp", "/**/test/*.c", "/**/test/*.cpp"],
        project_features=[
            "TABLE_SCREEN",
            "TRACEABILITY_SCREEN",
            "TRACEABILITY_MATRIX_SCREEN",
            "PROJECT_STATISTICS_SCREEN",
            "REQUIREMENT_TO_SOURCE_TRACEABILITY",
        ],
        user_plugin=LinkExport(),
    )
