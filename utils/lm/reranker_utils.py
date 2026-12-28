"""Reranker 懒加载与 token 计算。"""
from common.config.settings import settings

_model = None


def get_reranker():
    global _model
    if _model is None:
        from FlagEmbedding import FlagReranker
        _model = FlagReranker(model_name_or_path=settings.reranker_path, device=settings.reranker_device, use_fp16=settings.reranker_fp16)
    return _model


def token_ids(text: str) -> list[int]:
    """直接取底层 Token ID，避免快速分词器在仅计数时打印超长警告。"""
    tokenizer = get_reranker().tokenizer
    backend = getattr(tokenizer, "backend_tokenizer", None)
    if backend is not None:
        return list(backend.encode(text, add_special_tokens=False).ids)
    return list(tokenizer.convert_tokens_to_ids(tokenizer.tokenize(text)))


def token_count(text: str) -> int:
    return len(token_ids(text))
