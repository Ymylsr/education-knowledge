"""教育意图规则优先，模糊课程问题再交给 LLM 分类。"""
import json
import re

from processor.query_processor.state import QueryState
from utils.lm.llm_utils import get_llm
from utils.prompt_utils import load_prompt

QUESTION_TYPES = ("单选题", "多选题", "判断题", "填空题", "简答题", "编程题")
REVEAL_WORDS = ("查看答案", "看答案", "显示答案", "公布答案", "答案是什么", "告诉我答案")


def _extract_entities(query: str, filters: dict) -> dict:
    entities = dict(filters or {})
    quoted = re.search(r"[《「]([^》」]+)[》」]", query)
    question_code = re.search(r"\b[a-zA-Z0-9_]+_q\d+\b", query)
    course_code = re.search(r"\b[a-z][a-z0-9_]+_m\d+\b", query)
    bank = re.search(r"([\w\u4e00-\u9fff-]+题库)", query)
    if quoted and not entities.get("course_name") and not entities.get("bank_name"):
        entities["course_name"] = quoted.group(1)
    if question_code:
        entities["question_code"] = question_code.group(0)
    if course_code:
        entities["course_code"] = course_code.group(0)
    if bank:
        entities["bank_name"] = bank.group(1)
    for question_type in QUESTION_TYPES:
        if question_type in query:
            entities["question_type"] = question_type
            break
    keyword = query
    for word in (*REVEAL_WORDS, *QUESTION_TYPES, "我想了解", "适合哪些人", "适合人群", "前置知识", "项目实战", "请", "帮我", "查询", "查找", "搜索", "介绍", "一下", "有哪些", "有什么", "相关", "题目", "课程", "题库", "课时", "学时", "详情", "具体", "的", "？", "?"):
        keyword = keyword.replace(word, " ")
    keyword = re.sub(r"\s+", " ", keyword).strip(" ，,。.")
    if len(keyword) > 80:
        keyword = ""
    entities.setdefault("keyword", keyword)
    return entities


def _rule_intent(query: str, filters: dict) -> str:
    if query.strip() in {"你好", "您好", "在吗", "谢谢", "再见", "你是谁"}:
        return "chat"
    if any(word in query for word in REVEAL_WORDS):
        return "question_search"
    if re.search(r"题库.*(有哪些|列表|多少|数量)|有哪些.*题库", query):
        return "bank_list"
    if any(word in query for word in ("题目", *QUESTION_TYPES)) or filters.get("question_code") or filters.get("bank_name"):
        return "question_search"
    if re.search(r"课程.*(列表|有哪些|推荐)|有哪些.*课程|推荐.*课程", query):
        return "course_list"
    if filters.get("course_code") or "课程详情" in query or re.search(r"\b[a-z][a-z0-9_]+_m\d+\b", query):
        return "course_detail"
    if "课程" in query and re.search(r"详情|具体|课时|学时|适合|前置|项目实战", query):
        return "course_detail"
    return ""


def run(state: QueryState) -> QueryState:
    query = state.get("rewritten_query") or state["query"]
    filters = state.get("filters", {})
    intent = _rule_intent(query, filters)
    entities = _extract_entities(query, filters)
    reason = "规则路由"
    if not intent and "课程" in query:
        try:
            history = "\n".join(f"{row.get('role')}: {row.get('text', '')}" for row in state.get("history", [])[-4:])
            response = get_llm(json_mode=True).invoke(load_prompt("intent", history=history, query=query))
            data = json.loads(response.content)
            intent = data.get("intent", "knowledge_qa")
            entities.update({key: value for key, value in data.get("entities", {}).items() if value})
            reason = data.get("reason", "模型分类")
        except Exception:
            intent = "knowledge_qa"
            reason = "模型分类失败，降级综合问答"
    if not intent:
        intent = "knowledge_qa"
    if intent == "course_detail" and not any(entities.get(key) for key in ("course_code", "course_name", "keyword")):
        intent = "clarify"
        reason = "缺少课程名称或编码"
    if intent == "question_search" and any(word in state["query"] for word in REVEAL_WORDS):
        state["question_mode"] = "detail"
        for row in reversed(state.get("history", [])):
            for citation in row.get("citations", []):
                if citation.get("question_code"):
                    entities["question_code"] = citation["question_code"]
                    break
            if entities.get("question_code"):
                break
        if not entities.get("question_code"):
            intent = "clarify"
            reason = "查看答案前需要确定具体题目"
    state["intent"] = intent
    state["entities"] = entities
    state["route_reason"] = reason
    state["question_mode"] = state.get("question_mode", "detail")
    return state
