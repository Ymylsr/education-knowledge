"""通过 Streamable HTTP MCP 工具联网补充资料，失败只降级当前分支。"""
import asyncio
import json
import re

from agents.mcp import MCPServerStreamableHttp

from common.config.settings import settings
from common.logging.logger import logger
from models.content import KnowledgeChunk, SourceMetadata
from processor.query_processor.state import QueryState


def _metadata(title: str, url: str) -> SourceMetadata:
    return SourceMetadata(content_type="web", source_id=url or "web", source_file=title, source_path=url, chapter_name=title)


async def _call_search(query: str) -> str | None:
    """连接 MCP、选择搜索工具并返回文本；无搜索工具时返回 None。"""
    headers = {"Authorization": f"Bearer {settings.openai_api_key}"} if settings.openai_api_key else {}
    server = MCPServerStreamableHttp(
        params={"url": settings.mcp_base_url, "headers": headers, "timeout": 60},
        cache_tools_list=True,
        name="education-web-search",
        max_retry_attempts=2,
    )
    async with server:
        tools = await server.list_tools()
        selected = [tool for tool in tools if "search" in tool.name.lower()]
        if not selected:
            return None
        result = await server.call_tool(tool_name=selected[0].name, arguments={"query": query, "count": 5})
        return "\n".join(text for item in result.content if (text := getattr(item, "text", "")))


def _result_rows(output: str) -> list[dict]:
    """兼容百炼 pages 对象和 JSON 数组两种返回形式。"""
    try:
        payload = json.loads(output)
    except (json.JSONDecodeError, TypeError):
        match = re.search(r"\[.*\]", str(output), re.DOTALL)
        if not match:
            return []
        payload = json.loads(match.group(0))
    if isinstance(payload, list):
        return payload
    if isinstance(payload, dict):
        rows = payload.get("pages") or payload.get("results") or []
        return rows if isinstance(rows, list) else []
    return []


def run(state: QueryState) -> dict:
    if not state.get("use_web", True) or not settings.web_search_enabled:
        return {"web_search_result": []}
    if not settings.mcp_base_url:
        return {"web_search_result": [], "web_warning": "未配置 MCP 联网地址"}
    query = state.get("rewritten_query") or state["query"]
    try:
        output = asyncio.run(_call_search(query))
        if output is None:
            return {"web_search_result": [], "web_warning": "MCP 未提供 search 工具"}
        chunks = []
        for index, row in enumerate(_result_rows(output)[:5]):
            if not isinstance(row, dict):
                continue
            title = str(row.get("title") or "网络资料")
            snippet = str(row.get("snippet") or "").strip()
            url = str(row.get("url") or "")
            if snippet:
                chunks.append(KnowledgeChunk(chunk_id=f"web-{index}", text=snippet, title=title, metadata=_metadata(title, url), part=index + 1, retrieval_type="web", url=url))
        if not chunks and str(output).strip():
            chunks = [KnowledgeChunk(chunk_id="web-0", text=str(output), title="网络检索结果", metadata=_metadata("网络检索结果", ""), retrieval_type="web")]
        return {"web_search_result": chunks}
    except Exception as exc:
        logger.warning("联网检索失败：{}", exc)
        return {"web_search_result": [], "web_warning": str(exc)}
