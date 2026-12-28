"""课程与题目整篇成块；普通文档按标题聚合后长切短合。"""
from __future__ import annotations

import re
from pathlib import Path

from common.config.settings import settings
from models.content import ContentType, KnowledgeChunk, SourceMetadata
from models.course import Course
from models.question import Question
from utils.id_utils import stable_chunk_id, text_hash
from utils.text_splitter import split_text


def _metadata(content_type: str, source_id: str, source: Path, **values) -> SourceMetadata:
    return SourceMetadata(content_type=content_type, source_id=source_id, source_file=source.name, source_path=str(source), **values)


def chunks_for_courses(courses: list[Course], source_id: str, source: Path) -> list[KnowledgeChunk]:
    result = []
    for course in courses:
        section = course.course_code or course.course_name
        metadata = _metadata(ContentType.COURSE, source_id, source, course_series=course.series_name, course_code=course.course_code, course_name=course.course_name, chapter_name=course.course_name)
        text = f"课程系列：{course.series_name}\n系列编码：{course.series_code}\n{course.raw_text}"
        result.append(KnowledgeChunk(stable_chunk_id(source_id, section, 1), text, metadata, title=course.course_name))
    return result


def chunks_for_questions(questions: list[Question], source_id: str, source: Path) -> list[KnowledgeChunk]:
    result = []
    for question in questions:
        metadata = _metadata(ContentType.QUESTION, source_id, source, bank_name=question.bank_name, bank_code=question.bank_code, question_code=question.question_code, question_type=question.question_type, chapter_name=question.bank_name)
        result.append(KnowledgeChunk(stable_chunk_id(source_id, question.question_code, 1), question.raw_text, metadata, title=question.question_code))
    return result


def _sections(text: str, fallback_title: str) -> list[tuple[str, str]]:
    matches = list(re.finditer(r"^#{1,6}\s+(.+)$", text, re.MULTILINE))
    if not matches:
        return [(fallback_title, text)] if text.strip() else []
    sections = []
    if text[:matches[0].start()].strip():
        sections.append((fallback_title, text[:matches[0].start()].strip()))
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        sections.append((match.group(1).strip(), text[match.start():end].strip()))
    return sections


def split_document(text: str, content_type: str, source_id: str, source: Path) -> list[KnowledgeChunk]:
    grouped: list[tuple[str, str]] = []
    current_title, current_text = "", ""
    for title, section in _sections(text, source.stem):
        if current_text and len(current_text) + len(section) > settings.chunk_size:
            grouped.append((current_title, current_text))
            current_title, current_text = title, section
        else:
            current_title = current_title or title
            current_text = f"{current_text}\n\n{section}".strip()
    if current_text:
        grouped.append((current_title, current_text))

    result: list[KnowledgeChunk] = []
    for title, block in grouped:
        pieces = []
        for piece in split_text(block, settings.chunk_size, settings.chunk_overlap):
            if len(piece) <= settings.chunk_max_size:
                pieces.append(piece)
            else:
                pieces.extend(piece[i:i + settings.chunk_max_size] for i in range(0, len(piece), settings.chunk_max_size))
        for piece in pieces:
            section_key = f"{title}|{text_hash(piece)[:12]}"
            metadata = _metadata(content_type, source_id, source, chapter_name=title, project_name=source.stem if content_type == ContentType.PROJECT_DOC else "", course_name=source.stem if content_type == ContentType.COURSE_DOC else "")
            result.append(KnowledgeChunk(stable_chunk_id(source_id, section_key, len(result) + 1), piece, metadata, title=title, part=len(result) + 1))
    return result
