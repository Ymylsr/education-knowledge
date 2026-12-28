"""结构化结果直接格式化；综合问答依据检索资料生成并保留真实引用。"""
from __future__ import annotations

from common.logging.logger import logger
from processor.query_processor.state import QueryState
from services.citation_service import build_citations, structured_citation
from utils.lm.llm_utils import get_llm
from utils.prompt_utils import load_prompt
from utils.sse_utils import push


def _course_line(row: dict, ref: int) -> str:
    return f"{ref}. **{row.get('course_name', '')}**（{row.get('course_code') or '无编码'}）｜{row.get('series_name', '')}｜{row.get('lesson_count', 0)} 课时 / {row.get('hours', 0)} 学时"


def _format_structured(state: QueryState) -> tuple[str, list[dict]]:
    intent = state["intent"]
    rows = state.get("structured_result", [])
    if state.get("requires_clarification"):
        lines = ["找到多门可能匹配的课程，请明确课程名称或编码：", *[_course_line(row, index) for index, row in enumerate(rows, 1)]]
        citations = [structured_citation(row, "course_intro", index) for index, row in enumerate(rows, 1)]
        return "\n".join(lines), citations
    if not rows:
        return "未在已导入的教育资料中找到匹配结果。请检查名称、编码或筛选条件。", []
    if intent == "course_list":
        return "找到以下课程：\n" + "\n".join(_course_line(row, index) for index, row in enumerate(rows, 1)), [structured_citation(row, "course_intro", index) for index, row in enumerate(rows, 1)]
    if intent == "course_detail":
        row = rows[0]
        fields = [
            f"# {row.get('course_name', '')}", f"- 所属系列：{row.get('series_name', '')}",
            f"- 课程编码：{row.get('course_code') or '资料未提供'}", f"- 课程分类：{row.get('category') or '资料未提供'}",
            f"- 课时/学时：{row.get('lesson_count', 0)} / {row.get('hours', 0)}",
            f"- 适合人群：{'、'.join(row.get('audience', [])) or '资料未提供'}",
            f"- 学习目标：{'、'.join(row.get('objectives', [])) or '资料未提供'}",
            f"- 课程描述：{row.get('description') or '资料未提供'}",
            f"- 前置知识：{row.get('prerequisites') or '资料未提供'}",
            f"- 项目实战：{row.get('project_practice') or '资料未提供'}",
        ]
        return "\n".join(fields), [structured_citation(row, "course_intro", 1)]
    if intent == "bank_list":
        return "找到以下题库：\n" + "\n".join(f"{index}. **{row.get('bank_name', '')}**（{row.get('bank_code', '')}），共 {row.get('count', 0)} 题" for index, row in enumerate(rows, 1)), []
    citations = []
    blocks = []
    for index, row in enumerate(rows, 1):
        options = "\n".join(row.get("options", []))
        block = f"### {index}. {row.get('question_code', '')}\n题型：{row.get('question_type', '')}\n\n{row.get('stem', '')}"
        if options:
            block += f"\n\n{options}"
        if row.get("answer_hidden"):
            block += "\n\n*练习模式：答案与解析已隐藏。作答后可输入“查看答案”。*"
        else:
            block += f"\n\n**答案：** {row.get('answer', '')}\n\n**解析：** {row.get('explanation', '')}"
        blocks.append(block)
        citations.append(structured_citation(row, "question", index))
    return "\n\n".join(blocks), citations


def run(state: QueryState) -> QueryState:
    intent = state.get("intent", "knowledge_qa")
    if intent == "chat":
        answer, citations = "你好，我可以帮你查询课程、项目资料和题库。请告诉我具体想查什么。", []
    elif intent == "clarify":
        answer, citations = "请补充具体的课程名称、题库名称或题目编码，我再继续查询。", []
    elif intent in {"course_list", "course_detail", "bank_list", "question_search"}:
        answer, citations = _format_structured(state)
    else:
        chunks = state.get("rerank_result", [])
        if not chunks:
            answer, citations = "当前本地知识库和联网检索均未获得可用资料，无法可靠回答这个问题。", []
            if state.get("warnings"):
                answer += "\n\n部分检索渠道不可用：" + "；".join(state["warnings"])
        else:
            context = "\n\n".join(f"[{index}] 来源：{chunk.title or chunk.metadata.source_file}\n{chunk.text}" for index, chunk in enumerate(chunks, 1))[:12000]
            prompt = load_prompt("answer", query=state.get("rewritten_query") or state["query"], question_mode=state.get("question_mode", "detail"), context=context)
            if state.get("is_stream") and state.get("session_id"):
                parts = []
                for event in get_llm().stream(prompt):
                    text = event.content if isinstance(event.content, str) else str(event.content)
                    if text:
                        parts.append(text)
                        push(state["session_id"], "answer", {"text": text})
                answer = "".join(parts)
            else:
                response = get_llm().invoke(prompt)
                answer = response.content if isinstance(response.content, str) else str(response.content)
            citations = build_citations(answer, chunks)
    state["answer"] = answer
    state["citations"] = citations
    if state.get("is_stream") and state.get("session_id") and intent != "knowledge_qa":
        push(state["session_id"], "answer", {"text": answer})
    logger.info("查询完成 intent={} citations={}", intent, len(citations))
    return state
