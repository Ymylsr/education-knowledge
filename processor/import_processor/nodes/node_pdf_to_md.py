"""PDF 通过 MinerU 转换；MD 在入口已复制到任务输出目录。"""
from pathlib import Path

from common.config.settings import settings
from processor.import_processor.state import ImportState
from services.import_task_service import import_task_service
from utils.clients.mineru_client import mineru_client


def run(state: ImportState) -> ImportState:
    task_id = state["task_id"]
    source = Path(state["source_path"])
    if source.suffix.lower() == ".pdf":
        # PDF 的输出始终位于当前任务目录，避免写入原资料目录。
        markdown = mineru_client.convert(source, settings.output_root / task_id)
        state["markdown_path"] = str(markdown)
        state["image_base_dir"] = str(markdown.parent)
    markdown_path = Path(state["markdown_path"])
    state["markdown_text"] = markdown_path.read_text(encoding="utf-8-sig")
    if not state["markdown_text"].strip():
        raise ValueError("文件没有可导入的文本内容")
    import_task_service.event(task_id, "pdf_to_md", "completed", str(markdown_path))
    return state
