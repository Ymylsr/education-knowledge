from processor.query_processor.nodes.node_intent_route import run


def route(query, history=None):
    return run({"query": query, "rewritten_query": query, "history": history or [], "filters": {}, "question_mode": "practice"})


def test_rule_routes():
    assert route("有哪些 Python 课程？")["intent"] == "course_list"
    assert route("有哪些题库？")["intent"] == "bank_list"
    assert route("你好")["intent"] == "chat"
    detail = route("Python课程适合哪些人")
    assert detail["intent"] == "course_detail"
    assert detail["entities"]["keyword"] == "Python"
    result = route("函数相关单选题")
    assert result["intent"] == "question_search"
    assert result["entities"]["question_type"] == "单选题"
    assert result["entities"]["keyword"] == "函数"


def test_reveal_requires_a_real_previous_question():
    result = route("查看答案")
    assert result["intent"] == "clarify"
    history = [{"role": "assistant", "citations": [{"question_code": "python_bank_q001"}]}]
    result = route("查看答案", history)
    assert result["intent"] == "question_search"
    assert result["entities"]["question_code"] == "python_bank_q001"
    assert result["question_mode"] == "detail"
