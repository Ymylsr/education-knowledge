"""加权 RRF；允许任意检索分支为空。"""
from models.content import KnowledgeChunk
from processor.query_processor.state import QueryState


def _result_key(chunk: KnowledgeChunk) -> str:
    # 与参考一致：本地切片按 chunk_id 去重；联网结果按 URL 去重。
    return chunk.url or chunk.chunk_id or chunk.dedupe_key


def fuse_results(result_lists: list[list[KnowledgeChunk]], k: int = 60, max_results: int = 40, weights: list[float] | None = None) -> list[KnowledgeChunk]:
    scores: dict[str, float] = {}
    documents: dict[str, KnowledgeChunk] = {}
    weights = weights or [1.0, 0.8, 0.6]
    for list_index, documents_in_list in enumerate(result_lists):
        for rank, chunk in enumerate(documents_in_list, start=1):
            key = _result_key(chunk)
            scores[key] = scores.get(key, 0.0) + weights[min(list_index, len(weights) - 1)] / (k + rank)
            documents.setdefault(key, chunk)
    ranked = sorted(documents.values(), key=lambda chunk: scores[_result_key(chunk)], reverse=True)
    for chunk in ranked:
        key = _result_key(chunk)
        chunk.score = scores[key]
    return ranked[:max_results]


def run(state: QueryState) -> QueryState:
    # 与参考流程一致：普通/HyDE 先各按 0.5 权重融合并取 Top 5；
    # 联网结果不参与这一轮，留给 Rerank 前合并。
    state["rrf_result"] = fuse_results([
        state.get("search_embedding_result", []),
        state.get("search_embedding_hyde_result", []),
    ], max_results=5, weights=[0.5, 0.5])
    state["warnings"] = [state[key] for key in ("local_warning", "hyde_warning", "web_warning") if state.get(key)]
    return state
