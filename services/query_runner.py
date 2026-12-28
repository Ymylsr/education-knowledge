"""查询事务边界：加载正序历史、执行图、保存用户与助手消息。"""
from common.config.settings import settings
from models.chat import QueryRequest
from processor.query_processor.main_graph import query_graph
from repositories.mongo_repository import mongo_repository


def run_query(request: QueryRequest, session_id: str) -> dict:
    history = mongo_repository.recent_messages(session_id, settings.history_limit)
    filters = {
        key: value for key, value in {
            "content_type": request.content_type, "course_name": request.course_name,
            "project_name": request.project_name, "bank_name": request.bank_name,
            "question_type": request.question_type,
        }.items() if value
    }
    mongo_repository.save_message(session_id, "user", request.query)
    result = query_graph.invoke({
        "query": request.query, "session_id": session_id, "is_stream": request.is_stream,
        "history": history, "filters": filters, "question_mode": request.question_mode,
        "use_web": request.use_web,
    })
    response = {
        "session_id": session_id, "answer": result.get("answer", ""),
        "citations": result.get("citations", []), "intent": result.get("intent", ""),
        "route_reason": result.get("route_reason", ""), "structured_result": result.get("structured_result", []),
        "warnings": result.get("warnings", []),
    }
    mongo_repository.save_message(session_id, "assistant", response["answer"], citations=response["citations"], intent=response["intent"])
    return response
