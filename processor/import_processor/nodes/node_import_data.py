"""所有前置步骤成功后，替换 Milvus 与 MongoDB 中该来源的数据。"""
from models.content import ContentType
from processor.import_processor.state import ImportState
from repositories.milvus_repository import milvus_repository
from repositories.mongo_repository import mongo_repository
from services.import_task_service import import_task_service


def run(state: ImportState) -> ImportState:
    source_id = state["source_id"]
    milvus_repository.replace_source(source_id, state["chunks"])
    if state["content_type"] == ContentType.COURSE:
        mongo_repository.replace_courses(source_id, [course.to_dict() for course in state.get("courses", [])])
    elif state["content_type"] == ContentType.QUESTION:
        mongo_repository.replace_questions(source_id, [question.to_dict() for question in state.get("questions", [])])
    warnings = state.get("warnings", [])
    status = "partial_failed" if warnings else "completed"
    import_task_service.update(state["task_id"], status, source_id=source_id, content_hash=state["content_hash"], content_type=state["content_type"], chunk_count=state["chunk_count"], warnings=warnings, errors=[])
    import_task_service.event(state["task_id"], "import_data", status, f"入库 {state['chunk_count']} 个切片")
    state["status"] = status
    return state
