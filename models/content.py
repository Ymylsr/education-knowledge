"""跨导入与查询流程的统一内容模型。"""
from __future__ import annotations

from dataclasses import asdict, dataclass, field
from enum import StrEnum
from typing import Any


class ContentType(StrEnum):
    COURSE = "course_intro"
    COURSE_DOC = "course_doc"
    PROJECT_DOC = "project_doc"
    QUESTION = "question"


CONTENT_TYPE_LABELS = {
    ContentType.COURSE: "课程介绍",
    ContentType.COURSE_DOC: "课程文档",
    ContentType.PROJECT_DOC: "项目文档",
    ContentType.QUESTION: "题目",
}


@dataclass
class SourceMetadata:
    content_type: str
    source_id: str
    source_file: str
    source_path: str
    course_series: str = ""
    course_code: str = ""
    course_name: str = ""
    project_name: str = ""
    chapter_name: str = ""
    bank_name: str = ""
    bank_code: str = ""
    question_code: str = ""
    question_type: str = ""

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class KnowledgeChunk:
    chunk_id: str
    text: str
    metadata: SourceMetadata
    title: str = ""
    part: int = 1
    dense_vector: list[float] = field(default_factory=list, repr=False)
    sparse_vector: dict[int, float] = field(default_factory=dict, repr=False)
    score: float = 0.0
    retrieval_type: str = "milvus"
    url: str = ""

    @property
    def dedupe_key(self) -> str:
        m = self.metadata
        return "|".join((m.content_type, m.source_id, m.question_code or m.chapter_name, str(self.part)))

    def citation(self) -> dict[str, str]:
        m = self.metadata
        return {
            "content_type": m.content_type,
            "course_series": m.course_series,
            "course_name": m.course_name,
            "project_name": m.project_name,
            "chapter_name": m.chapter_name,
            "bank_name": m.bank_name,
            "question_code": m.question_code,
            "question_type": m.question_type,
            "source_file": m.source_file,
            "source_path": m.source_path,
            "url": self.url,
        }

    def to_milvus(self) -> dict[str, Any]:
        data = {
            "chunk_id": self.chunk_id,
            "text": self.text,
            "title": self.title,
            "part": self.part,
            "dense_vector": self.dense_vector,
            "sparse_vector": self.sparse_vector,
            **self.metadata.to_dict(),
        }
        return data
