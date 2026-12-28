"""结合正序历史改写指代问题；无历史时不调用模型。"""
from processor.query_processor.state import QueryState
from utils.lm.llm_utils import get_llm


def run(state: QueryState) -> QueryState:
    history = state.get("history", [])
    query = state["query"].strip()
    if not history or query in {"查看答案", "看答案", "显示答案", "公布答案"}:
        state["rewritten_query"] = query
        return state
    recent = "\n".join(f"{row.get('role')}: {row.get('text', '')}" for row in history[-6:])
    prompt = f"根据对话历史，把当前问题改写成可独立检索的问题。保留原始课程名、题库名和题目编码，不回答问题，不补充历史没有的事实。若原问题已独立则原样返回。\n历史：\n{recent}\n当前问题：{query}"
    try:
        state["rewritten_query"] = get_llm().invoke(prompt).content.strip() or query
    except Exception:
        state["rewritten_query"] = query
    return state
