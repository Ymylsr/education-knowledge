"""稳定标识与文本哈希。"""
import hashlib
import uuid


def new_id() -> str:
    return str(uuid.uuid4())


def text_hash(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def bytes_hash(content: bytes) -> str:
    return hashlib.sha256(content).hexdigest()


def stable_chunk_id(source_id: str, section: str, part: int) -> str:
    return text_hash(f"{source_id}|{section}|{part}")[:32]
