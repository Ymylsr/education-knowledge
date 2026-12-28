from fastapi.testclient import TestClient

from api import import_service, query_service


def test_import_rejects_docx_without_creating_task(monkeypatch):
    called = []
    monkeypatch.setattr(import_service.import_task_service, "create", lambda *args: called.append(args))
    client = TestClient(import_service.app)
    response = client.post("/import", files={"file": ("课程.docx", b"content", "application/vnd.openxmlformats-officedocument.wordprocessingml.document")})
    assert response.status_code == 415
    assert "文件类型不匹配" in response.json()["detail"]
    assert not called


def test_md_upload_is_accepted(monkeypatch):
    monkeypatch.setattr(import_service.import_task_service, "create", lambda *args, **kwargs: "task-1")
    monkeypatch.setattr(import_service, "run_import", lambda *args: None)
    client = TestClient(import_service.app)
    response = client.post("/import", files={"file": ("课程.md", "# 标题".encode(), "text/markdown")})
    assert response.status_code == 200
    assert response.json()["task_id"] == "task-1"


def test_non_stream_query_response(monkeypatch):
    monkeypatch.setattr(query_service, "run_query", lambda request, session: {"session_id": session, "answer": "测试答案", "citations": [], "intent": "course_list", "structured_result": []})
    client = TestClient(query_service.app)
    response = client.post("/query", json={"query": "有哪些课程", "session_id": "s1"})
    assert response.status_code == 200
    assert response.json()["answer"] == "测试答案"


def test_stream_query_returns_final_event(monkeypatch):
    monkeypatch.setattr(query_service, "run_query", lambda request, session: {"session_id": session, "answer": "流式答案", "citations": [], "intent": "course_list", "structured_result": []})
    client = TestClient(query_service.app)
    with client.stream("POST", "/query/stream", json={"query": "有哪些课程", "session_id": "stream-1"}) as response:
        body = "".join(response.iter_text())
    assert response.status_code == 200
    assert "event: final" in body
    assert "流式答案" in body


def test_root_routes_open_pages():
    import_response = TestClient(import_service.app).get("/", follow_redirects=True)
    query_response = TestClient(query_service.app).get("/", follow_redirects=True)
    assert import_response.status_code == 200
    assert query_response.status_code == 200
    assert "教育知识库" in import_response.text
    assert "教育知识库" in query_response.text


def test_health():
    assert TestClient(query_service.app).get("/health").json() == {"status": "ok"}
    response = TestClient(import_service.app).get("/health").json()
    assert response["supported_types"] == [".md", ".pdf"]
