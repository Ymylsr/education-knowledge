"""按资料真实标题结构解析课程与题库，不推断缺失关联。"""
from __future__ import annotations

import re
from pathlib import Path

from models.course import Course
from models.question import Question
from utils.text_utils import clean_mark, normalize_text, split_csv


def _field(text: str, name: str) -> str:
    match = re.search(rf"^\s*-\s*(?:\*\*{re.escape(name)}\*\*|{re.escape(name)}):\s*(.*)$", text, re.MULTILINE)
    return match.group(1).strip() if match else ""


def parse_courses(text: str, source: Path) -> list[Course]:
    text = normalize_text(text)
    series_matches = list(re.finditer(r"^##\s+(.+)$", text, re.MULTILINE))
    courses: list[Course] = []
    for index, series_match in enumerate(series_matches):
        series_end = series_matches[index + 1].start() if index + 1 < len(series_matches) else len(text)
        series_text = text[series_match.start():series_end]
        series_name = series_match.group(1).strip()
        series_code = _field(series_text, "系列编码")
        series_description = _field(series_text, "描述")
        category = _field(series_text, "课程分类")
        audience = split_csv(_field(series_text, "适合人群"))
        objectives = split_csv(_field(series_text, "学习目标"))
        grades = split_csv(_field(series_text, "适合年级"))
        # 真实资料使用“### 课程”容器和加粗列表项；同时兼容直接以三级标题命名的课程。
        course_matches = list(re.finditer(r"^-\s*\*\*([^*\n]+)\*\*\s*$", series_text, re.MULTILINE))
        course_name_group = 1
        if not course_matches:
            course_matches = [match for match in re.finditer(r"^###\s+(.+)$", series_text, re.MULTILINE) if match.group(1).strip() != "课程"]
        for course_index, course_match in enumerate(course_matches):
            end = course_matches[course_index + 1].start() if course_index + 1 < len(course_matches) else len(series_text)
            block = series_text[course_match.start():end].strip()
            info = re.search(r"编码:\s*([^,，\n]+)", block)
            lessons = re.search(r"课时:\s*(\d+)", block)
            hours = re.search(r"学时:\s*([\d.]+)", block)
            courses.append(Course(
                series_name=series_name, series_code=series_code, course_name=course_match.group(1).strip(),
                course_code=info.group(1).strip() if info else "", description=_field(block, "描述"),
                category=category, audience=audience, objectives=objectives, grades=grades,
                lesson_count=int(lessons.group(1)) if lessons else 0, hours=float(hours.group(1)) if hours else 0.0,
                project_practice=_field(block, "项目实战"), prerequisites=_field(block, "前置知识"),
                source_file=source.name, source_path=str(source), raw_text=block,
            ))
    return courses


def parse_questions(text: str, source: Path) -> list[Question]:
    text = normalize_text(text)
    bank_matches = list(re.finditer(r"^##\s+(.+)$", text, re.MULTILINE))
    questions: list[Question] = []
    for bank_index, bank_match in enumerate(bank_matches):
        bank_end = bank_matches[bank_index + 1].start() if bank_index + 1 < len(bank_matches) else len(text)
        bank_text = text[bank_match.start():bank_end]
        bank_name = bank_match.group(1).strip()
        code_match = re.search(r"^-\s*题库编码:\s*(.+)$", bank_text, re.MULTILINE)
        bank_code = code_match.group(1).strip() if code_match else ""
        matches = list(re.finditer(r"^###\s+(\S+)\s*$", bank_text, re.MULTILINE))
        for index, match in enumerate(matches):
            end = matches[index + 1].start() if index + 1 < len(matches) else len(bank_text)
            block = bank_text[match.start():end].strip()
            stem_match = re.search(r"^-\s*\*\*题干\*\*:\s*(.*?)(?=^-\s*\*\*(?:选项|答案)\*\*:)", block, re.MULTILINE | re.DOTALL)
            answer_match = re.search(r"^-\s*\*\*答案\*\*:\s*(.*?)(?=^-\s*\*\*解析\*\*:|\Z)", block, re.MULTILINE | re.DOTALL)
            explanation_match = re.search(r"^-\s*\*\*解析\*\*:\s*(.*)\Z", block, re.MULTILINE | re.DOTALL)
            option_match = re.search(r"^-\s*\*\*选项\*\*:\s*\n(.*?)(?=^-\s*\*\*答案\*\*:)", block, re.MULTILINE | re.DOTALL)
            options = [line.strip() for line in option_match.group(1).splitlines() if re.match(r"^[A-Z][.、]\s*", line.strip())] if option_match else []
            questions.append(Question(
                bank_name=bank_name, bank_code=bank_code, question_code=match.group(1).strip(),
                question_type=_field(block, "题型"), stem=stem_match.group(1).strip() if stem_match else "",
                options=options, answer=answer_match.group(1).strip() if answer_match else "",
                explanation=explanation_match.group(1).strip() if explanation_match else "",
                source_file=source.name, source_path=str(source), raw_text=block,
            ))
    return questions
