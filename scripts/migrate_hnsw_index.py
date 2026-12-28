"""将现有教育集合索引迁移为参考掌柜智库参数；只重建索引，不删除向量数据。"""
from __future__ import annotations

import time

from common.config.settings import settings
from repositories.milvus_repository import milvus_repository

TARGET_INDEXES = [
    {
        "field_name": "dense_vector",
        "index_name": "dense_vector_index",
        "index_type": "HNSW",
        "metric_type": "COSINE",
        "params": {"M": 64, "efConstruction": 100},
    },
    {
        "field_name": "sparse_vector",
        "index_name": "sparse_vector_index",
        "index_type": "SPARSE_INVERTED_INDEX",
        "metric_type": "IP",
        "params": {"inverted_index_algo": "DAAT_MAXSCORE"},
    },
]


def describe_indexes(client) -> list[dict]:
    name = settings.chunks_collection
    return [client.describe_index(name, index_name) for index_name in client.list_indexes(name)]


def drop_indexes(client, descriptions: list[dict]) -> None:
    for description in descriptions:
        client.drop_index(settings.chunks_collection, description["index_name"])


def create_indexes(client, descriptions: list[dict]) -> None:
    index_params = client.prepare_index_params()
    for description in descriptions:
        kwargs = {
            "field_name": description["field_name"],
            "index_name": description["index_name"],
            "index_type": description["index_type"],
            "metric_type": description["metric_type"],
        }
        if description.get("params"):
            kwargs["params"] = description["params"]
        index_params.add_index(**kwargs)
    client.create_index(settings.chunks_collection, index_params=index_params)


def matches_target(description: dict, target: dict) -> bool:
    if any(description.get(key) != target[key] for key in ("field_name", "index_name", "index_type", "metric_type")):
        return False
    actual_params = description.get("params", {})
    # describe_index 可能把 M/efConstruction 等参数嵌套返回，也可能展开到顶层。
    return all(str(actual_params.get(key, description.get(key))) == str(value) for key, value in target["params"].items())


def wait_until_finished(client, index_name: str, timeout: int = 180) -> dict:
    deadline = time.monotonic() + timeout
    while True:
        description = client.describe_index(settings.chunks_collection, index_name)
        if description.get("state") == "Finished":
            return description
        if time.monotonic() >= deadline:
            raise TimeoutError(f"索引构建超时：{index_name}，最后状态：{description}")
        time.sleep(1)


def main() -> None:
    client = milvus_repository.client
    name = settings.chunks_collection
    before_count = client.get_collection_stats(name)["row_count"]
    before = describe_indexes(client)
    if len(before) == 2 and all(any(matches_target(description, target) for description in before) for target in TARGET_INDEXES):
        final = [wait_until_finished(client, target["index_name"]) for target in TARGET_INDEXES]
        print(f"MIGRATION_OK 索引已符合参考配置，无需重复迁移；row_count={before_count}")
        for description in final:
            print(description)
        return

    print(f"迁移前 row_count={before_count}，indexes={before}")
    client.release_collection(name)
    try:
        drop_indexes(client, before)
        create_indexes(client, TARGET_INDEXES)
    except Exception as migration_error:
        # 数据始终保留；若迁移失败，尽力恢复迁移前的索引定义。
        try:
            drop_indexes(client, describe_indexes(client))
            if before:
                create_indexes(client, before)
            client.load_collection(name)
        except Exception as rollback_error:
            raise RuntimeError(f"索引迁移失败且原索引恢复失败：{rollback_error}") from migration_error
        raise RuntimeError(f"索引迁移失败，已尝试恢复原索引：{migration_error}") from migration_error
    finally:
        client.load_collection(name)

    after_count = client.get_collection_stats(name)["row_count"]
    if after_count != before_count:
        raise AssertionError(f"迁移前后数据量不一致：{before_count} -> {after_count}")
    final = []
    for target in TARGET_INDEXES:
        description = wait_until_finished(client, target["index_name"])
        if not matches_target(description, target):
            raise AssertionError(f"索引参数不一致：{description}")
        final.append(description)
    print(f"MIGRATION_OK row_count={after_count}")
    for description in final:
        print(description)


if __name__ == "__main__":
    main()
