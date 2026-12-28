"""导入图共享状态，字段均为可选以支持条件路径。"""
from typing import TypedDict

from models.content import KnowledgeChunk
from models.course import Course
from models.question import Question


class ImportState(TypedDict, total=False):
    task_id: str
    source_path: str
    original_filename: str
    content_type: str
    source_id: str
    content_hash: str
    skipped: bool
    markdown_path: str
    markdown_text: str
    image_base_dir: str
    warnings: list[str]
    errors: list[str]
    courses: list[Course]
    questions: list[Question]
    chunks: list[KnowledgeChunk]
    chunk_count: int
    status: str
