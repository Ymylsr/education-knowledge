from repositories import milvus_repository as module
from repositories.milvus_repository import MilvusRepository


class FakeSchema:
    def add_field(self, *args, **kwargs):
        return None


class FakeIndexParams:
    def __init__(self):
        self.calls = []

    def add_index(self, *args, **kwargs):
        self.calls.append((args, kwargs))


class FakeClient:
    def __init__(self, exists=False):
        self.exists = exists
        self.index_params = FakeIndexParams()
        self.search_calls = []

    def has_collection(self, name):
        return self.exists

    def load_collection(self, name):
        return None

    def create_schema(self, **kwargs):
        return FakeSchema()

    def prepare_index_params(self):
        return self.index_params

    def create_collection(self, *args, **kwargs):
        return None

    def hybrid_search(self, **kwargs):
        self.search_calls.append(kwargs)
        return [[]]


def test_new_collection_uses_reference_hnsw_and_sparse_parameters():
    client = FakeClient(exists=False)
    repository = MilvusRepository()
    repository._client = client
    repository._ensure_collection()
    dense = next(call for call in client.index_params.calls if call[1]["index_name"] == "dense_vector_index")
    sparse = next(call for call in client.index_params.calls if call[1]["index_name"] == "sparse_vector_index")
    assert dense[1]["index_type"] == "HNSW"
    assert dense[1]["metric_type"] == "COSINE"
    assert dense[1]["params"] == {"M": 64, "efConstruction": 100}
    assert sparse[1]["params"] == {"inverted_index_algo": "DAAT_MAXSCORE"}


def test_hybrid_search_uses_reference_defaults(monkeypatch):
    client = FakeClient(exists=True)
    repository = MilvusRepository()
    repository._client = client
    monkeypatch.setattr(module, "generate_embeddings", lambda texts: {"dense": [[0.1]], "sparse": [{1: 0.2}]})
    ranker_calls = []

    class FakeWeightedRanker:
        def __init__(self, *args, **kwargs):
            ranker_calls.append((args, kwargs))

    class FakeRequest:
        def __init__(self, **kwargs):
            self.kwargs = kwargs

    monkeypatch.setattr(module, "WeightedRanker", FakeWeightedRanker)
    monkeypatch.setattr(module, "AnnSearchRequest", FakeRequest)
    assert repository.hybrid_search("问题") == []
    requests = client.search_calls[0]["reqs"]
    assert requests[0].kwargs["param"] == {"metric_type": "COSINE"}
    assert requests[0].kwargs["limit"] == 5
    assert requests[1].kwargs["param"] == {"metric_type": "IP"}
    assert ranker_calls == [((0.5, 0.5), {"norm_score": True})]
