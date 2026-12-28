"""Milvus 教育知识集合与混合检索。"""
from __future__ import annotations

from typing import Any

from pymilvus import AnnSearchRequest, DataType, MilvusClient, RRFRanker, WeightedRanker

from common.config.settings import settings
from models.content import KnowledgeChunk, SourceMetadata
from utils.lm.embedding_utils import generate_embeddings


class MilvusRepository:
    def __init__(self):
        self._client = None

    @property
    def client(self):
        if self._client is None:
            self._client = MilvusClient(uri=settings.milvus_url)
            self._ensure_collection()
        return self._client

    def _ensure_collection(self) -> None:
        name = settings.chunks_collection
        if self._client.has_collection(name):
            self._client.load_collection(name)
            return
        schema = self._client.create_schema(auto_id=False, enable_dynamic_field=False)
        schema.add_field("chunk_id", DataType.VARCHAR, is_primary=True, max_length=64)
        schema.add_field("text", DataType.VARCHAR, max_length=65535)
        schema.add_field("title", DataType.VARCHAR, max_length=1024)
        schema.add_field("part", DataType.INT64)
        schema.add_field("content_type", DataType.VARCHAR, max_length=64)
        for field_name in ("source_id", "source_file", "source_path", "course_series", "course_code", "course_name", "project_name", "chapter_name", "bank_name", "bank_code", "question_code", "question_type"):
            schema.add_field(field_name, DataType.VARCHAR, max_length=4096)
        schema.add_field("dense_vector", DataType.FLOAT_VECTOR, dim=1024)
        schema.add_field("sparse_vector", DataType.SPARSE_FLOAT_VECTOR)
        index = self._client.prepare_index_params()
        index.add_index(
            "dense_vector",
            index_name="dense_vector_index",
            index_type="HNSW",
            metric_type="COSINE",
            params={"M": 64, "efConstruction": 100},
        )
        index.add_index(
            "sparse_vector",
            index_name="sparse_vector_index",
            index_type="SPARSE_INVERTED_INDEX",
            metric_type="IP",
            params={"inverted_index_algo": "DAAT_MAXSCORE"},
        )
        self._client.create_collection(name, schema=schema, index_params=index)
        self._client.load_collection(name)

    def replace_source(self, source_id: str, chunks: list[KnowledgeChunk]) -> None:
        """仅在解析与向量化全部成功后替换该来源旧数据。"""
        escaped = source_id.replace("\\", "\\\\").replace('"', '\\"')
        self.client.delete(collection_name=settings.chunks_collection, filter=f'source_id == "{escaped}"')
        rows = [chunk.to_milvus() for chunk in chunks]
        for start in range(0, len(rows), 100):
            self.client.insert(collection_name=settings.chunks_collection, data=rows[start:start + 100])

    @staticmethod
    def _filter(metadata: dict[str, str] | None) -> str:
        if not metadata:
            return ""
        clauses = []
        for key in ("content_type", "course_code", "project_name", "bank_code", "question_type"):
            value = (metadata or {}).get(key, "")
            if value:
                escaped = value.replace("\\", "\\\\").replace('"', '\\"')
                clauses.append(f'{key} == "{escaped}"')
        return " && ".join(clauses)

    def hybrid_search(self, query: str, metadata: dict[str, str] | None = None, limit: int = 5, rerank_type: str = "weighted", dense_weight: float = 0.5, norm_score: bool = True) -> list[KnowledgeChunk]:
        encoded = generate_embeddings([query])
        dense, sparse = encoded["dense"][0], encoded["sparse"][0]
        filter_expr = self._filter(metadata)
        requests = [
            AnnSearchRequest(data=[dense], anns_field="dense_vector", param={"metric_type": "COSINE"}, limit=limit, expr=filter_expr),
            AnnSearchRequest(data=[sparse], anns_field="sparse_vector", param={"metric_type": "IP"}, limit=limit, expr=filter_expr),
        ]
        ranker = WeightedRanker(dense_weight, 1.0 - dense_weight, norm_score=norm_score) if rerank_type == "weighted" else RRFRanker()
        output_fields = ["chunk_id", "text", "title", "part", "content_type", "source_id", "source_file", "source_path", "course_series", "course_code", "course_name", "project_name", "chapter_name", "bank_name", "bank_code", "question_code", "question_type"]
        hits = self.client.hybrid_search(collection_name=settings.chunks_collection, reqs=requests, ranker=ranker, limit=limit, output_fields=output_fields)
        return [self._to_chunk(hit) for hit in (hits[0] if hits else [])]

    @staticmethod
    def _to_chunk(hit: Any) -> KnowledgeChunk:
        entity = hit.get("entity", hit)
        metadata = SourceMetadata(**{key: entity.get(key, "") or "" for key in SourceMetadata.__dataclass_fields__})
        return KnowledgeChunk(
            chunk_id=entity.get("chunk_id", ""), text=entity.get("text", ""), metadata=metadata,
            title=entity.get("title", ""), part=entity.get("part", 1), score=float(hit.get("distance", hit.get("score", 0.0)) or 0.0),
        )


milvus_repository = MilvusRepository()
