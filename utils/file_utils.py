"""文件类型与路径校验。"""
from pathlib import Path

from common.config.settings import settings
from common.exceptions.errors import UnsupportedFileTypeError

SUPPORTED_SUFFIXES = {".pdf", ".md"}


def validate_source_file(path: str | Path) -> Path:
    source = Path(path)
    if source.suffix.lower() not in SUPPORTED_SUFFIXES:
        raise UnsupportedFileTypeError(f"文件类型不匹配：仅支持 PDF、MD，收到 {source.suffix or '无后缀'}")
    if not source.is_file():
        raise FileNotFoundError(f"文件不存在：{source}")
    if source.stat().st_size > settings.import_max_file_mb * 1024 * 1024:
        raise ValueError(f"文件超过 {settings.import_max_file_mb} MB 限制")
    return source
