"""BGE-M3 稠密/稀疏向量，模型只在首次使用时加载。"""
from common.config.settings import settings

_model = None


def get_embedding_model():
    global _model
    if _model is None:
        from pymilvus.model.hybrid import BGEM3EmbeddingFunction
        _model = BGEM3EmbeddingFunction(model_name=settings.bge_m3_path, device=settings.bge_device, use_fp16=settings.bge_fp16, normalize_embeddings=True)
    return _model


def generate_embeddings(texts: list[str]) -> dict[str, list]:
    if not texts:
        return {"dense": [], "sparse": []}
    encoded = get_embedding_model().encode_documents(texts)
    sparse_result = []
    for index in range(len(texts)):
        start, end = encoded["sparse"].indptr[index:index + 2]
        sparse_result.append(dict(zip(encoded["sparse"].indices[start:end].tolist(), encoded["sparse"].data[start:end].tolist())))
    return {"dense": [row.tolist() for row in encoded["dense"]], "sparse": sparse_result}
