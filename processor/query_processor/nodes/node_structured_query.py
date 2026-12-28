"""课程、题库、题目优先执行 MongoDB 精确/条件查询。"""
from processor.query_processor.state import QueryState
from repositories.mongo_repository import mongo_repository
from services.course_service import search_courses
from services.question_service import search_questions


def run(state: QueryState) -> QueryState:
    intent = state["intent"]
    entities = state.get("entities", {})
    if intent in {"course_list", "course_detail"}:
        rows = search_courses(entities)
    elif intent == "bank_list":
        rows = mongo_repository.list_banks(entities.get("bank_name") or entities.get("keyword", ""))
    else:
        rows = search_questions(entities, state.get("question_mode", "detail"))
    if intent == "course_detail" and len(rows) > 1 and not entities.get("course_code"):
        state["requires_clarification"] = True
    state["structured_result"] = rows
    return state
