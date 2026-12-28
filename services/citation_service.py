"""只使用真实检索结果构造引用，不采纳模型虚构的来源。"""
import re

from models.content import KnowledgeChunk


def build_citations(answer: str, chunks: list[KnowledgeChunk]) -> list[dict]:
    indices = []
    for value in re.findall(r"\[(\d+)\]", answer):
        index = int(value) - 1
        if 0 <= index < len(chunks) and index not in indices:
            indices.append(index)
    if not indices and chunks:
        indices = list(range(min(5, len(chunks))))
    citations = []
    for index in indices:
        citation = chunks[index].citation()
        citation["ref"] = str(index + 1)
        citations.append(citation)
    return citations


def structured_citation(row: dict, content_type: str, ref: int) -> dict:
    return {
        "ref": str(ref), "content_type": content_type,
        "course_series": row.get("series_name", ""), "course_name": row.get("course_name", ""),
        "course_code": row.get("course_code", ""), "project_name": row.get("project_name", ""),
        "bank_name": row.get("bank_name", ""), "bank_code": row.get("bank_code", ""),
        "question_code": row.get("question_code", ""), "question_type": row.get("question_type", ""),
        "source_file": row.get("source_file", ""), "source_path": row.get("source_path", ""), "url": "",
    }
