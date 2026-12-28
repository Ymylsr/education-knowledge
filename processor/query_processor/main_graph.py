"""教育查询图：精确业务查询与多路 RAG 分流。"""
from langgraph.graph import END, START, StateGraph

from processor.query_processor.nodes import node_answer_output, node_intent_route, node_query_rewrite, node_rerank, node_rrf, node_search_embedding, node_search_hyde, node_structured_query, node_web_search_mcp
from processor.query_processor.state import QueryState


def _route(state: QueryState) -> str:
    if state.get("intent") in {"course_list", "course_detail", "bank_list", "question_search"}:
        return "structured"
    if state.get("intent") in {"chat", "clarify"}:
        return "answer"
    return "multi"


def _dispatch(state: QueryState) -> dict:
    return {}


def build_query_graph():
    graph = StateGraph(QueryState)
    graph.add_node("query_rewrite", node_query_rewrite.run)
    graph.add_node("intent_route", node_intent_route.run)
    graph.add_node("structured_query", node_structured_query.run)
    graph.add_node("multi_search", _dispatch)
    graph.add_node("search_embedding", node_search_embedding.run)
    graph.add_node("search_hyde", node_search_hyde.run)
    graph.add_node("web_search", node_web_search_mcp.run)
    graph.add_node("rrf", node_rrf.run)
    graph.add_node("rerank", node_rerank.run)
    graph.add_node("answer_output", node_answer_output.run)
    graph.add_edge(START, "query_rewrite")
    graph.add_edge("query_rewrite", "intent_route")
    graph.add_conditional_edges("intent_route", _route, {"structured": "structured_query", "multi": "multi_search", "answer": "answer_output"})
    graph.add_edge("structured_query", "answer_output")
    graph.add_edge("multi_search", "search_embedding")
    graph.add_edge("multi_search", "search_hyde")
    graph.add_edge("multi_search", "web_search")
    graph.add_edge("search_embedding", "rrf")
    graph.add_edge("search_hyde", "rrf")
    graph.add_edge("web_search", "rrf")
    graph.add_edge("rrf", "rerank")
    graph.add_edge("rerank", "answer_output")
    graph.add_edge("answer_output", END)
    return graph.compile()


query_graph = build_query_graph()
