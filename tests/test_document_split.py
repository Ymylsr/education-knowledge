from pathlib import Path

from models.content import ContentType
from models.course import Course
from models.question import Question
from services.document_splitter import chunks_for_courses, chunks_for_questions, split_document


def test_course_and_question_stay_whole(tmp_path: Path):
    course = Course("系列", "s", "课程", "c", raw_text="课程内容" * 500)
    course_chunks = chunks_for_courses([course], "source", tmp_path / "课程介绍.md")
    assert len(course_chunks) == 1
    assert "课程内容" in course_chunks[0].text
    question = Question("题库", "b", "b_q001", "简答题", "题干", answer="答案", raw_text="题干\n答案\n解析" * 100)
    question_chunks = chunks_for_questions([question], "source", tmp_path / "题目资料.md")
    assert len(question_chunks) == 1
    assert question_chunks[0].metadata.question_code == "b_q001"


def test_document_metadata_and_max_size(tmp_path: Path):
    text = "# 第一章\n" + "这是项目实现说明。" * 300 + "\n# 第二章\n简短内容"
    chunks = split_document(text, ContentType.PROJECT_DOC, "source", tmp_path / "项目.md")
    assert chunks
    assert all(len(chunk.text) <= 1000 for chunk in chunks)
    assert all(chunk.metadata.content_type == "project_doc" for chunk in chunks)
    assert all(chunk.metadata.project_name == "项目" for chunk in chunks)
    assert len({chunk.chunk_id for chunk in chunks}) == len(chunks)
