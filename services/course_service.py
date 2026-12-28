"""课程精确列表和详情查询。"""
from repositories.mongo_repository import mongo_repository


def search_courses(entities: dict, limit: int = 20) -> list[dict]:
    rows = mongo_repository.search_courses(keyword=entities.get("course_name") or entities.get("keyword", ""), course_code=entities.get("course_code", ""), limit=limit)
    return [{key: value for key, value in row.items() if key not in {"_id", "raw_text", "source_id"}} for row in rows]
