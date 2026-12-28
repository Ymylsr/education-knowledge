"""生成带完整教育元数据的知识切片。"""
from pathlib import Path

from models.content import ContentType
from processor.import_processor.state import ImportState
from services.document_splitter import chunks_for_courses, chunks_for_questions, split_document
from services.import_task_service import import_task_service


def run(state: ImportState) -> ImportState:
    content_type = state["content_type"]
    source = Path(state["source_path"])
    if content_type == ContentType.COURSE:
        chunks = chunks_for_courses(state.get("courses", []), state["source_id"], source)
    elif content_type == ContentType.QUESTION:
        chunks = chunks_for_questions(state.get("questions", []), state["source_id"], source)
    else:
        chunks = split_document(state["markdown_text"], content_type, state["source_id"], source)
    if not chunks:
        raise ValueError("文档切分结果为空")
    state["chunks"] = chunks
    state["chunk_count"] = len(chunks)
    import_task_service.event(state["task_id"], "document_split", "completed", f"切片 {len(chunks)} 个")
    return state
