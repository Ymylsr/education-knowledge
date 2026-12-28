"""教育知识查询、历史和 SSE 服务。"""
import asyncio

from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, RedirectResponse, StreamingResponse

from common.config.settings import PROJECT_ROOT
from common.logging.logger import logger
from models.chat import QueryRequest
from repositories.mongo_repository import mongo_repository
from services.query_runner import run_query
from utils.id_utils import new_id
from utils.sse_utils import create_session, event_stream, push

app = FastAPI(title="教育知识库查询服务", version="0.1.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])


@app.get("/", include_in_schema=False)
def index():
    return RedirectResponse(url="/chat.html")


@app.get("/health")
def health():
    return {"status": "ok"}


def _stream_response(request: QueryRequest, http_request: Request):
    session_id = request.session_id or new_id()
    request = request.model_copy(update={"session_id": session_id, "is_stream": True})
    create_session(session_id)

    async def worker():
        try:
            result = await asyncio.to_thread(run_query, request, session_id)
            push(session_id, "final", result)
        except Exception as exc:
            logger.exception("流式查询失败 session={}", session_id)
            push(session_id, "error", {"message": str(exc)})
        finally:
            push(session_id, "close", {})

    asyncio.create_task(worker())
    return StreamingResponse(event_stream(session_id, http_request), media_type="text/event-stream", headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"})


@app.post("/query")
async def query(request: QueryRequest, http_request: Request):
    session_id = request.session_id or new_id()
    if request.is_stream:
        return _stream_response(request, http_request)
    try:
        return await asyncio.to_thread(run_query, request, session_id)
    except Exception as exc:
        logger.exception("查询失败 session={}", session_id)
        raise HTTPException(status_code=500, detail=str(exc)) from exc


@app.post("/query/stream")
async def query_stream(request: QueryRequest, http_request: Request):
    return _stream_response(request, http_request)


@app.get("/sessions/{session_id}/history")
def history(session_id: str):
    return {"session_id": session_id, "messages": mongo_repository.recent_messages(session_id, 50)}


@app.delete("/sessions/{session_id}/history")
def clear_history(session_id: str):
    return {"session_id": session_id, "deleted": mongo_repository.clear_history(session_id)}


@app.get("/chat.html", include_in_schema=False)
def chat_page():
    return FileResponse(PROJECT_ROOT / "page" / "chat.html")
