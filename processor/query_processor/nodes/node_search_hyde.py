"""HyDE：生成假设资料，再进行独立混合检索。"""
from common.logging.logger import logger
from processor.query_processor.state import QueryState
from repositories.milvus_repository import milvus_repository
from utils.lm.llm_utils import get_llm
from utils.prompt_utils import load_prompt


def run(state: QueryState) -> QueryState:
    query = state.get("rewritten_query") or state["query"]
    try:
        hypothetical = get_llm().invoke(load_prompt("hyde", query=query)).content
        hyde_input = f"问题:{query}\n 假设性回答:{hypothetical}"
        filters = {key: value for key, value in state.get("entities", {}).items() if key in {"content_type", "course_code", "project_name", "bank_code", "question_type"} and value}
        result = milvus_repository.hybrid_search(hyde_input, filters, limit=5)
        for chunk in result:
            chunk.retrieval_type = "hyde"
        return {"search_embedding_hyde_result": result}
    except Exception as exc:
        logger.warning("HyDE 检索失败：{}", exc)
        return {"search_embedding_hyde_result": [], "hyde_warning": str(exc)}
