"""集中配置：项目配置优先，参考环境只补充未设置的共享变量。"""
from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parents[2]
load_dotenv(PROJECT_ROOT / ".env", override=False)
_reference_env = os.getenv(
    "REFERENCE_ENV_FILE",
    r"D:\ymy\shangGuiGu\xiangmu\zhanggui\xiangmu\shopkeeper-brain-1019\.env",
)
if _reference_env and Path(_reference_env).is_file():
    load_dotenv(_reference_env, override=False)
# 独立数据配置不允许被参考项目同名变量覆盖；项目 .env 已优先加载。
_DEFAULT_DATA_ROOT = PROJECT_ROOT.parent / "尚硅谷大模型项目实战之掌柜智库实战" / "1.资料" / "教育" / "数据"


def _bool(name: str, default: bool = False) -> bool:
    value = os.getenv(name)
    return default if value is None else value.strip().lower() in {"1", "true", "yes", "on"}


def _int(name: str, default: int) -> int:
    try:
        return int(os.getenv(name, default))
    except (TypeError, ValueError):
        return default


@dataclass(frozen=True)
class Settings:
    project_root: Path = PROJECT_ROOT
    data_root: Path = Path(os.getenv("EDU_DATA_ROOT", str(_DEFAULT_DATA_ROOT)))
    output_root: Path = PROJECT_ROOT / "output"
    mongo_url: str = os.getenv("MONGO_URL", "mongodb://localhost:27017")
    mongo_db_name: str = "education_knowledge_base"
    milvus_url: str = os.getenv("MILVUS_URL", "http://localhost:19530")
    chunks_collection: str = "edu_kb_chunks"
    minio_endpoint: str = os.getenv("MINIO_ENDPOINT", "localhost:9000")
    minio_access_key: str = os.getenv("MINIO_ACCESS_KEY", "")
    minio_secret_key: str = os.getenv("MINIO_SECRET_KEY", "")
    minio_bucket: str = "education-knowledge-base"
    minio_img_dir: str = "/images"
    minio_secure: bool = _bool("MINIO_SECURE")
    openai_base_url: str = os.getenv("OPENAI_BASE_URL", "")
    openai_api_key: str = os.getenv("OPENAI_API_KEY", "")
    llm_model: str = os.getenv("LLM_DEFAULT_MODEL", "qwen3-32b")
    vl_model: str = os.getenv("VL_MODEL", "qwen-vl-plus")
    llm_temperature: float = float(os.getenv("LLM_DEFAULT_TEMPERATURE", "0.1"))
    bge_m3_path: str = os.getenv("BGE_M3_PATH", "BAAI/bge-m3")
    bge_device: str = os.getenv("BGE_DEVICE", "cpu")
    bge_fp16: bool = _bool("BGE_FP16")
    reranker_path: str = os.getenv("BGE_RERANKER_LARGE", "BAAI/bge-reranker-large")
    reranker_device: str = os.getenv("BGE_RERANKER_DEVICE", "cpu")
    reranker_fp16: bool = _bool("BGE_RERANKER_FP16")
    mineru_base_url: str = os.getenv("MINERU_BASE_URL", "")
    mineru_api_token: str = os.getenv("MINERU_API_TOKEN", "")
    mcp_base_url: str = os.getenv("MCP_DASHSCOPE_BASE_URL", "")
    chunk_size: int = _int("CHUNK_SIZE", 600)
    chunk_overlap: int = _int("CHUNK_OVERLAP", 50)
    chunk_min: int = _int("CHUNK_MIN", 400)
    chunk_max_size: int = _int("CHUNK_MAX_SIZE", 1000)
    history_limit: int = _int("HISTORY_LIMIT", 10)
    web_search_enabled: bool = _bool("WEB_SEARCH_ENABLED", True)
    import_max_file_mb: int = _int("IMPORT_MAX_FILE_MB", 100)


settings = Settings()
