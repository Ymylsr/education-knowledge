"""查询图状态。"""
from typing import TypedDict

from models.content import KnowledgeChunk


class QueryState(TypedDict, total=False):
    query: str
    rewritten_query: str
    session_id: str
    is_stream: bool
    history: list[dict]
    intent: str
    route_reason: str
    entities: dict
    filters: dict
    question_mode: str
    use_web: bool
    web_query: str
    search_embedding_result: list[KnowledgeChunk]
    search_embedding_hyde_result: list[KnowledgeChunk]
    web_search_result: list[KnowledgeChunk]
    structured_result: list[dict]
    rrf_result: list[KnowledgeChunk]
    rerank_result: list[KnowledgeChunk]
    warnings: list[str]
    local_warning: str
    hyde_warning: str
    web_warning: str
    answer: str
    citations: list[dict]
    requires_clarification: bool
