"""知识导入 LangGraph：PDF/MD → 图片 → 解析 → 切分 → 向量 → 入库。"""
from langgraph.graph import END, START, StateGraph

from processor.import_processor.nodes import node_content_parse, node_document_split, node_embedding, node_entry, node_import_data, node_md_image, node_pdf_to_md
from processor.import_processor.state import ImportState
from services.import_task_service import import_task_service


def _after_entry(state: ImportState) -> str:
    return END if state.get("skipped") else "pdf_to_md"


def build_import_graph():
    graph = StateGraph(ImportState)
    graph.add_node("entry", node_entry.run)
    graph.add_node("pdf_to_md", node_pdf_to_md.run)
    graph.add_node("md_image", node_md_image.run)
    graph.add_node("content_parse", node_content_parse.run)
    graph.add_node("document_split", node_document_split.run)
    graph.add_node("embedding", node_embedding.run)
    graph.add_node("import_data", node_import_data.run)
    graph.add_edge(START, "entry")
    graph.add_conditional_edges("entry", _after_entry, {END: END, "pdf_to_md": "pdf_to_md"})
    graph.add_edge("pdf_to_md", "md_image")
    graph.add_edge("md_image", "content_parse")
    graph.add_edge("content_parse", "document_split")
    graph.add_edge("document_split", "embedding")
    graph.add_edge("embedding", "import_data")
    graph.add_edge("import_data", END)
    return graph.compile()


import_graph = build_import_graph()


def run_import(task_id: str, source_path: str, content_type: str = "", original_filename: str = "") -> ImportState:
    try:
        result = import_graph.invoke({"task_id": task_id, "source_path": source_path, "content_type": content_type, "original_filename": original_filename})
        if result.get("skipped"):
            import_task_service.update(task_id, "completed", skipped=True, chunk_count=0, source_id=result["source_id"], content_hash=result["content_hash"])
        return result
    except Exception as exc:
        import_task_service.update(task_id, "failed", errors=[str(exc)])
        import_task_service.event(task_id, "workflow", "failed", str(exc))
        raise
