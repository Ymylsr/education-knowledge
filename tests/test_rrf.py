from models.content import KnowledgeChunk, SourceMetadata
from processor.query_processor.nodes.node_rerank import dynamic_top_k
from processor.query_processor.nodes.node_rrf import fuse_results, run as run_rrf


def chunk(chunk_id, text):
    return KnowledgeChunk(chunk_id, text, SourceMetadata("course_doc", "source", "a.md", "a.md", chapter_name="章节"))


def test_rrf_allows_empty_branches():
    assert fuse_results([[], [], []]) == []
    result = fuse_results([[chunk("a", "甲")], [], []])
    assert len(result) == 1
    assert result[0].score > 0


def test_rrf_deduplicates_same_chunk_across_lists():
    result = fuse_results([[chunk("a", "甲")], [chunk("a", "甲")], []])
    assert len(result) == 1
    assert result[0].score > 1 / 60


def test_reference_rrf_limits_to_five_and_leaves_web_for_rerank():
    local = [chunk(f"local-{index}", "本地") for index in range(6)]
    web = chunk("web", "联网")
    state = run_rrf({"search_embedding_result": local, "search_embedding_hyde_result": [], "web_search_result": [web]})
    assert len(state["rrf_result"]) == 5
    assert all(item.chunk_id != "web" for item in state["rrf_result"])


def test_dynamic_top_k_boundaries():
    assert dynamic_top_k([]) == 0
    assert dynamic_top_k([0.9, 0.8]) == 2
    assert dynamic_top_k([0.99, 0.98, 0.97, 0.1], gap_abs=0.5) == 3
    # 参考实现是绝对差值或相对差值任一成立就截断。
    assert dynamic_top_k([1.0, 0.7, 0.69], gap_abs=0.5, gap_ratio=0.25) == 1
