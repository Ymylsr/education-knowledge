"""OpenAI 兼容模型客户端，按需加载。"""
from langchain_openai import ChatOpenAI

from common.config.settings import settings

_cache: dict[tuple[str, bool], ChatOpenAI] = {}


def get_llm(model: str | None = None, json_mode: bool = False) -> ChatOpenAI:
    target = model or settings.llm_model
    key = (target, json_mode)
    if key not in _cache:
        if not settings.openai_api_key or not settings.openai_base_url:
            raise ValueError("未配置 OPENAI_API_KEY 或 OPENAI_BASE_URL")
        _cache[key] = ChatOpenAI(
            model=target,
            temperature=settings.llm_temperature,
            api_key=settings.openai_api_key,
            base_url=settings.openai_base_url,
            extra_body={"enable_thinking": False},
            model_kwargs={"response_format": {"type": "json_object"}} if json_mode else {},
        )
    return _cache[key]
