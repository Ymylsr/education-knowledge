"""题目查询与练习模式输出。"""
from repositories.mongo_repository import mongo_repository


def public_question(question: dict, mode: str) -> dict:
    data = {key: value for key, value in question.items() if key not in {"_id", "raw_text"}}
    if mode == "practice":
        data["answer"] = ""
        data["explanation"] = ""
        data["answer_hidden"] = True
    else:
        data["answer_hidden"] = False
    return data


def search_questions(entities: dict, mode: str, limit: int = 10) -> list[dict]:
    keyword = "" if entities.get("question_code") else entities.get("keyword", "")
    if entities.get("bank_name") and keyword in entities["bank_name"].replace("题库", ""):
        keyword = ""
    rows = mongo_repository.search_questions(
        keyword=keyword, bank_name=entities.get("bank_name", ""),
        bank_code=entities.get("bank_code", ""), question_type=entities.get("question_type", ""),
        question_code=entities.get("question_code", ""), limit=limit,
    )
    return [public_question(row, mode) for row in rows]
