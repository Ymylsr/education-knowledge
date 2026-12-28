"""只检查配置与路径，不自动连接或修改中间件。"""
from pathlib import Path

from common.config.settings import settings


def main():
    checks = {
        "资料目录": settings.data_root.is_dir(),
        "BGE-M3 路径已配置": bool(settings.bge_m3_path),
        "Reranker 路径已配置": bool(settings.reranker_path),
        "LLM 配置完整": bool(settings.openai_api_key and settings.openai_base_url),
        "MinerU 配置完整": bool(settings.mineru_api_token and settings.mineru_base_url),
        "MCP 地址已配置": bool(settings.mcp_base_url),
        "MinIO 密钥已配置": bool(settings.minio_access_key and settings.minio_secret_key),
        "Milvus 集合独立": settings.chunks_collection == "edu_kb_chunks",
        "Mongo 数据库独立": settings.mongo_db_name == "education_knowledge_base",
    }
    for name, passed in checks.items():
        print(f"[{'OK' if passed else 'CHECK'}] {name}")
    print(f"资料目录：{settings.data_root}")
    print("本脚本未连接数据库、未调用模型、未启动服务。")


if __name__ == "__main__":
    main()
