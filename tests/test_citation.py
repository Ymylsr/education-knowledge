from models.content import KnowledgeChunk, SourceMetadata
from services.citation_service import build_citations


def test_citations_only_come_from_actual_chunks():
    chunks = [KnowledgeChunk("1", "资料", SourceMetadata("course_doc", "s", "Python.md", "/Python.md", chapter_name="函数"))]
    citations = build_citations("根据资料[1]，函数这样定义。[99]", chunks)
    assert len(citations) == 1
    assert citations[0]["ref"] == "1"
    assert citations[0]["source_file"] == "Python.md"
