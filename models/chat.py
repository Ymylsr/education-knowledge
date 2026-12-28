"""聊天请求与响应模型。"""
from typing import Literal

from pydantic import BaseModel, Field


class QueryRequest(BaseModel):
    query: str = Field(min_length=1)
    session_id: str | None = None
    is_stream: bool = False
    content_type: str | None = None
    course_name: str | None = None
    project_name: str | None = None
    bank_name: str | None = None
    question_type: str | None = None
    question_mode: Literal["detail", "practice"] = "detail"
    use_web: bool = True
