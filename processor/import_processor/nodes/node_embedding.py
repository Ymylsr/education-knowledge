"""批量生成 BGE-M3 稠密与稀疏向量。"""
from processor.import_processor.state import ImportState
from services.import_task_service import import_task_service
from utils.lm.embedding_utils import generate_embeddings


def run(state: ImportState) -> ImportState:
    chunks = state.get("chunks", [])
    for start in range(0, len(chunks), 32):
        batch = chunks[start:start + 32]
        encoded = generate_embeddings([chunk.text for chunk in batch])
        for chunk, dense, sparse in zip(batch, encoded["dense"], encoded["sparse"]):
            chunk.dense_vector = dense
            chunk.sparse_vector = sparse
    import_task_service.event(state["task_id"], "embedding", "completed", f"向量化 {len(chunks)} 个切片")
    return state
