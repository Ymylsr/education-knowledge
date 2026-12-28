"""MCP 异步调用离线测试，不连接真实服务。"""
import json
from types import SimpleNamespace

from processor.query_processor.nodes import node_web_search_mcp


class FakeServer:
    cleaned = False
    received = None

    def __init__(self, **kwargs):
        FakeServer.received = kwargs

    async def __aenter__(self):
        return self

    async def __aexit__(self, exc_type, exc_value, traceback):
        FakeServer.cleaned = True

    async def list_tools(self):
        return [SimpleNamespace(name="bailian_web_search")]

    async def call_tool(self, tool_name, arguments):
        assert tool_name == "bailian_web_search"
        assert arguments == {"query": "RAG", "count": 5}
        text = json.dumps({"pages": [{"title": "真实资料", "snippet": "检索增强生成", "url": "https://example.com/rag"}]})
        return SimpleNamespace(content=[SimpleNamespace(text=text)])


def test_streamable_http_mcp_run(monkeypatch):
    monkeypatch.setattr(node_web_search_mcp, "MCPServerStreamableHttp", FakeServer)
    monkeypatch.setattr(node_web_search_mcp, "settings", SimpleNamespace(
        web_search_enabled=True,
        mcp_base_url="https://example.com/mcp",
        openai_api_key="test-key",
    ))
    FakeServer.cleaned = False
    result = node_web_search_mcp.run({"query": "RAG", "rewritten_query": "RAG", "use_web": True})
    chunks = result["web_search_result"]
    assert len(chunks) == 1
    assert chunks[0].title == "真实资料"
    assert chunks[0].url == "https://example.com/rag"
    assert chunks[0].retrieval_type == "web"
    assert FakeServer.received["params"]["headers"] == {"Authorization": "Bearer test-key"}
    assert FakeServer.cleaned is True


def test_parse_pages_and_array():
    pages = node_web_search_mcp._result_rows('{"pages":[{"title":"甲"}]}')
    array = node_web_search_mcp._result_rows('[{"title":"乙"}]')
    assert pages == [{"title": "甲"}]
    assert array == [{"title": "乙"}]
