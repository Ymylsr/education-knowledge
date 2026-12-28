"""本地图片上传 MinIO、VLM 摘要；失败保留文本并记录警告。"""
import base64
import re
from mimetypes import guess_type
from pathlib import Path

from langchain_core.messages import HumanMessage

from common.logging.logger import logger
from processor.import_processor.state import ImportState
from repositories.minio_repository import minio_repository
from services.import_task_service import import_task_service
from utils.lm.llm_utils import get_llm
from utils.prompt_utils import load_prompt
from common.config.settings import settings

IMAGE_PATTERN = re.compile(r"!\[(?P<alt>[^\]]*)\]\((?P<target>[^)]+)\)")


def _context(lines: list[str], index: int, radius: int = 8) -> str:
    selected = [line for line in lines[max(0, index - radius):index + radius + 1] if not line.lstrip().startswith("![")]
    return "\n".join(selected)[-2000:]


def run(state: ImportState) -> ImportState:
    task_id = state["task_id"]
    markdown_path = Path(state["markdown_path"])
    base_dir = Path(state.get("image_base_dir") or markdown_path.parent)
    lines = state["markdown_text"].splitlines()
    warnings = list(state.get("warnings", []))
    count = 0
    for match in list(IMAGE_PATTERN.finditer(state["markdown_text"])):
        target = match.group("target").strip()
        image_ref = target.split(" ", 1)[0].strip("<>")
        if image_ref.startswith(("http://", "https://", "data:")):
            continue
        image_path = (base_dir / image_ref).resolve()
        if not image_path.is_file():
            warnings.append(f"图片不存在：{image_ref}")
            continue
        line_index = state["markdown_text"][:match.start()].count("\n")
        summary = ""
        try:
            encoded = base64.b64encode(image_path.read_bytes()).decode("ascii")
            mime = guess_type(image_path.name)[0] or "image/png"
            message = HumanMessage(content=[
                {"type": "text", "text": load_prompt("image_summary", context=_context(lines, line_index))},
                {"type": "image_url", "image_url": {"url": f"data:{mime};base64,{encoded}"}},
            ])
            response = get_llm(settings.vl_model).invoke([message])
            summary = response.content if isinstance(response.content, str) else str(response.content)
        except Exception as exc:
            logger.warning("图片摘要失败 task={} image={} error={}", task_id, image_ref, exc)
            warnings.append(f"图片摘要失败：{image_ref}：{exc}")
        try:
            url = minio_repository.upload_image(state["source_id"], image_path)
            replacement = f"![{match.group('alt')}]({url})"
            if summary:
                replacement += f"\n\n> 图片摘要：{summary}"
            state["markdown_text"] = state["markdown_text"].replace(match.group(0), replacement, 1)
            count += 1
        except Exception as exc:
            logger.warning("图片上传失败 task={} image={} error={}", task_id, image_ref, exc)
            warnings.append(f"图片上传失败：{image_ref}：{exc}")
    markdown_path.write_text(state["markdown_text"], encoding="utf-8")
    state["warnings"] = warnings
    import_task_service.event(task_id, "md_image", "completed", f"处理图片 {count} 张，警告 {len(warnings)} 条")
    return state
