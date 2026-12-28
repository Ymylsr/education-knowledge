"""单进程 SSE 会话队列；任务与聊天历史仍由 MongoDB 持久化。"""
import asyncio
import json
import queue
from collections.abc import AsyncGenerator

from fastapi import Request

_sessions: dict[str, queue.Queue] = {}


def create_session(session_id: str) -> None:
    _sessions[session_id] = queue.Queue()


def push(session_id: str, event: str, data: dict) -> None:
    if session_id in _sessions:
        _sessions[session_id].put({"event": event, "data": data})


async def event_stream(session_id: str, request: Request) -> AsyncGenerator[str, None]:
    stream = _sessions.get(session_id)
    if stream is None:
        return
    loop = asyncio.get_running_loop()
    try:
        yield "event: ready\ndata: {}\n\n"
        while True:
            if await request.is_disconnected():
                break
            try:
                message = await loop.run_in_executor(None, stream.get, True, 1.0)
            except queue.Empty:
                yield ": keep-alive\n\n"
                continue
            if message["event"] == "close":
                break
            yield f"event: {message['event']}\ndata: {json.dumps(message['data'], ensure_ascii=False)}\n\n"
    finally:
        _sessions.pop(session_id, None)
