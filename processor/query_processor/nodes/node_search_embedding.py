"""普通 BGE-M3 混合向量检索。"""
from common.logging.logger import logger
from processor.query_processor.state import QueryState
from repositories.milvus_repository import milvus_repository


def run(state: QueryState) -> QueryState:
    try:
        filters = {key: value for key, value in state.get("entities", {}).items() if key in {"content_type", "course_code", "project_name", "bank_code", "question_type"} and value}
        result = milvus_repository.hybrid_search(state.get("rewritten_query") or state["query"], filters, limit=5)
        for chunk in result:
            chunk.retrieval_type = "local"
        return {"search_embedding_result": result}
    except Exception as exc:
        logger.warning("普通向量检索失败：{}", exc)
        return {"search_embedding_result": [], "local_warning": str(exc)}
