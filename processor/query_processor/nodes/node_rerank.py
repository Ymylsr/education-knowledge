"""参考掌柜智库：联网结果合并、Token 控制、Reranker 精排与动态 Top-K。"""
from common.logging.logger import logger
from models.content import KnowledgeChunk
from processor.query_processor.state import QueryState
from utils.lm.llm_utils import get_llm
from utils.lm.reranker_utils import get_reranker, token_count, token_ids
from utils.prompt_utils import load_prompt

RERANK_MAX_INPUT_TOKENS = 512
RERANK_SUMMARY_CHAR_RATIO = 1.3
RERANK_MIN_SUMMARY_CHARS = 50


def dynamic_top_k(scores: list[float], minimum: int = 1, maximum: int = 10, gap_ratio: float = 0.25, gap_abs: float = 0.5) -> int:
    """任一绝对/相对断崖条件成立即截断，与参考实现一致。"""
    if not scores:
        return 0
    keep = min(maximum, len(scores))
    for index in range(minimum - 1, keep - 1):
        current, following = scores[index], scores[index + 1]
        difference = current - following
        ratio = difference / current if current else 0.0
        if difference > gap_abs or ratio > gap_ratio:
            return index + 1
    return keep


def _enforce_token_limit(text: str, maximum: int) -> str:
    """模型精炼仍超限时按 Token 截短，避免 Reranker 内部再次超长。"""
    if token_count(text) <= maximum:
        return text
    tokenizer = get_reranker().tokenizer
    limited_ids = token_ids(text)[:maximum]
    return tokenizer.decode(limited_ids, skip_special_tokens=True)


def build_question_answer_pairs(chunks: list[KnowledgeChunk], query: str) -> list[list[str]]:
    """超出 Reranker 窗口时先用 LLM 精炼，不直接截断丢内容。"""
    question_tokens = token_count(query)
    available_tokens = RERANK_MAX_INPUT_TOKENS - 4 - question_tokens
    pairs: list[list[str]] = []
    for chunk in chunks:
        text = chunk.text
        if token_count(text) > available_tokens:
            char_limit = max(int(available_tokens / RERANK_SUMMARY_CHAR_RATIO), RERANK_MIN_SUMMARY_CHARS)
            response = get_llm().invoke(load_prompt("rerank_text_refine", question=query, answer=text, limit=char_limit))
            text = response.content if isinstance(response.content, str) else str(response.content)
            text = _enforce_token_limit(text, available_tokens)
        pairs.append([query, text])
    return pairs


def run(state: QueryState) -> QueryState:
    # 参考流程：普通/HyDE 已先完成 RRF；联网结果在这里才合并。
    chunks = [*state.get("rrf_result", []), *state.get("web_search_result", [])]
    if not chunks:
        state["rerank_result"] = []
        return state
    query = state.get("rewritten_query") or state["query"]
    try:
        pairs = build_question_answer_pairs(chunks, query)
        raw_scores = get_reranker().compute_score(pairs, normalize=True)
        if len(chunks) == 1 and not isinstance(raw_scores, (list, tuple)):
            raw_scores = [raw_scores]
        for chunk, score in zip(chunks, raw_scores):
            chunk.score = float(score)
        ranked = sorted(chunks, key=lambda chunk: chunk.score, reverse=True)
        keep = dynamic_top_k([chunk.score for chunk in ranked])
        state["rerank_result"] = ranked[:keep]
    except Exception as exc:
        logger.warning("Rerank 失败，降级使用融合顺序：{}", exc)
        state["warnings"] = [*state.get("warnings", []), f"Rerank 降级：{exc}"]
        state["rerank_result"] = chunks[:10]
    return state
