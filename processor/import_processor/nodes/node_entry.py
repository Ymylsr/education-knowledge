"""入口：格式校验、类型识别、稳定来源标识与去重。"""
import shutil
from pathlib import Path

from common.config.settings import settings
from common.logging.logger import logger
from models.content import ContentType
from processor.import_processor.state import ImportState
from repositories.mongo_repository import mongo_repository
from services.import_task_service import import_task_service
from utils.file_utils import validate_source_file
from utils.id_utils import bytes_hash, text_hash


def detect_content_type(path: Path) -> str:
    name = path.name.lower()
    if "课程介绍" in name:
        return ContentType.COURSE
    if "题目" in name or "题库" in name:
        return ContentType.QUESTION
    if "项目文档" in path.parts:
        return ContentType.PROJECT_DOC
    return ContentType.COURSE_DOC


def run(state: ImportState) -> ImportState:
    task_id = state["task_id"]
    source = validate_source_file(state["source_path"])
    content_type = state.get("content_type") or detect_content_type(source)
    if content_type not in {item.value for item in ContentType}:
        raise ValueError(f"未知内容类型：{content_type}")
    raw = source.read_bytes()
    try:
        identity = str(source.resolve().relative_to(settings.data_root.resolve()))
    except ValueError:
        identity = state.get("original_filename") or source.name
    source_id = text_hash(f"{content_type}|{identity}")
    content_hash = bytes_hash(raw)
    skipped = mongo_repository.source_already_imported(source_id, content_hash)
    output_dir = settings.output_root / task_id
    output_dir.mkdir(parents=True, exist_ok=True)
    markdown_path = source
    if source.suffix.lower() == ".md":
        markdown_path = output_dir / source.name
        shutil.copy2(source, markdown_path)
    result = {
        **state,
        "content_type": content_type,
        "source_id": source_id,
        "content_hash": content_hash,
        "skipped": skipped,
        "markdown_path": str(markdown_path),
        "image_base_dir": str(source.parent),
        "warnings": [],
        "errors": [],
    }
    import_task_service.update(task_id, "processing", source_id=source_id, content_hash=content_hash, content_type=content_type)
    import_task_service.event(task_id, "entry", "skipped" if skipped else "completed", f"类型：{content_type}")
    logger.info("导入入口 task={} type={} skipped={}", task_id, content_type, skipped)
    return result
