from types import SimpleNamespace

from models.content import KnowledgeChunk, SourceMetadata
from processor.query_processor.nodes import node_rerank, node_search_hyde
from utils.lm import reranker_utils


def chunk(chunk_id: str, text: str = "资料") -> KnowledgeChunk:
    return KnowledgeChunk(chunk_id, text, SourceMetadata("course_doc", "source", "a.md", "a.md"))


def test_hyde_embeds_question_and_hypothetical_answer(monkeypatch):
    captured = {}

    class FakeRepository:
        def hybrid_search(self, query, filters, limit):
            captured.update(query=query, filters=filters, limit=limit)
            return []

    class FakeLLM:
        def invoke(self, prompt):
            return SimpleNamespace(content="假设回答")

    monkeypatch.setattr(node_search_hyde, "milvus_repository", FakeRepository())
    monkeypatch.setattr(node_search_hyde, "get_llm", lambda: FakeLLM())
    result = node_search_hyde.run({"query": "原始问题", "rewritten_query": "改写问题", "entities": {}})
    assert result["search_embedding_hyde_result"] == []
    assert captured["query"] == "问题:改写问题\n 假设性回答:假设回答"
    assert captured["limit"] == 5


def test_rerank_merges_web_after_rrf_and_uses_normalized_scores(monkeypatch):
    captured = {}

    class FakeReranker:
        def compute_score(self, pairs, normalize):
            captured.update(pairs=pairs, normalize=normalize)
            return [0.85, 0.9]

    monkeypatch.setattr(node_rerank, "get_reranker", lambda: FakeReranker())
    monkeypatch.setattr(node_rerank, "build_question_answer_pairs", lambda chunks, query: [[query, item.text] for item in chunks])
    result = node_rerank.run({
        "query": "问题",
        "rrf_result": [chunk("local")],
        "web_search_result": [chunk("web")],
    })
    assert captured["normalize"] is True
    assert [item.chunk_id for item in result["rerank_result"]] == ["web", "local"]


def test_token_count_uses_tokenize_without_encoding_long_text(monkeypatch):
    class FakeTokenizer:
        def tokenize(self, text):
            return list(text)

        def convert_tokens_to_ids(self, tokens):
            return tokens

        def encode(self, *args, **kwargs):
            raise AssertionError("计数不应调用 transformers encode")

    monkeypatch.setattr(reranker_utils, "get_reranker", lambda: SimpleNamespace(tokenizer=FakeTokenizer()))
    assert reranker_utils.token_count("四个字符") == 4


def test_token_count_prefers_backend_tokenizer(monkeypatch):
    backend = SimpleNamespace(encode=lambda text, add_special_tokens: SimpleNamespace(ids=[1, 2, 3]))
    tokenizer = SimpleNamespace(backend_tokenizer=backend)
    monkeypatch.setattr(reranker_utils, "get_reranker", lambda: SimpleNamespace(tokenizer=tokenizer))
    assert reranker_utils.token_count("任意文本") == 3


def test_long_rerank_text_is_refined_instead_of_truncated(monkeypatch):
    prompts = []

    class FakeLLM:
        def invoke(self, prompt):
            prompts.append(prompt)
            return SimpleNamespace(content="精炼后的资料")

    monkeypatch.setattr(node_rerank, "token_count", lambda text: {"问题": 10, "很长的原始资料": 1000, "精炼后的资料": 10}[text])
    monkeypatch.setattr(node_rerank, "get_llm", lambda: FakeLLM())
    pairs = node_rerank.build_question_answer_pairs([chunk("long", "很长的原始资料")], "问题")
    assert pairs == [["问题", "精炼后的资料"]]
    assert "很长的原始资料" in prompts[0]


def test_refinement_that_ignores_limit_gets_token_safe_fallback(monkeypatch):
    class FakeTokenizer:
        def tokenize(self, text):
            return list(text)

        def convert_tokens_to_ids(self, tokens):
            return tokens

        def decode(self, token_ids, skip_special_tokens):
            return "".join(token_ids)

    class FakeLLM:
        def invoke(self, prompt):
            return SimpleNamespace(content="长" * 1000)

    monkeypatch.setattr(node_rerank, "token_count", len)
    monkeypatch.setattr(node_rerank, "token_ids", lambda text: list(text))
    monkeypatch.setattr(node_rerank, "get_llm", lambda: FakeLLM())
    monkeypatch.setattr(node_rerank, "get_reranker", lambda: SimpleNamespace(tokenizer=FakeTokenizer()))
    pairs = node_rerank.build_question_answer_pairs([chunk("long", "原" * 1000)], "问题")
    assert len(pairs[0][1]) == 512 - 4 - len("问题")
