"""按内容类型解析结构化课程与题目。"""
from pathlib import Path

from common.exceptions.errors import ContentParseError
from models.content import ContentType
from processor.import_processor.state import ImportState
from services.content_parser import parse_courses, parse_questions
from services.import_task_service import import_task_service


def run(state: ImportState) -> ImportState:
    source = Path(state["source_path"])
    content_type = state["content_type"]
    if content_type == ContentType.COURSE:
        state["courses"] = parse_courses(state["markdown_text"], source)
        if not state["courses"]:
            raise ContentParseError("未从课程介绍中解析到课程")
    elif content_type == ContentType.QUESTION:
        state["questions"] = parse_questions(state["markdown_text"], source)
        if not state["questions"]:
            raise ContentParseError("未从题目资料中解析到题目")
    import_task_service.event(state["task_id"], "content_parse", "completed", f"课程 {len(state.get('courses', []))}，题目 {len(state.get('questions', []))}")
    return state
