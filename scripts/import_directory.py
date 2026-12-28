"""批量导入已确认目录中的 PDF/MD；DOCX 等其他文件明确跳过。"""
import argparse
from pathlib import Path

from common.config.settings import settings
from processor.import_processor.main_graph import run_import
from services.import_task_service import import_task_service


def main():
    parser = argparse.ArgumentParser(description="教育知识库目录导入")
    parser.add_argument("root", nargs="?", default=str(settings.data_root))
    parser.add_argument("--content-type", default="", help="可选：强制指定四类内容类型")
    args = parser.parse_args()
    root = Path(args.root)
    if not root.is_dir():
        raise SystemExit(f"目录不存在：{root}")
    files = sorted(path for path in root.rglob("*") if path.is_file())
    supported = [path for path in files if path.suffix.lower() in {".pdf", ".md"}]
    skipped = len(files) - len(supported)
    completed, failed = 0, 0
    for source in supported:
        task_id = import_task_service.create(source.name, args.content_type, str(source))
        try:
            result = run_import(task_id, str(source), args.content_type, source.name)
            completed += 1
            print(f"[{result.get('status', 'completed')}] {source} -> {result.get('chunk_count', 0)} 切片")
        except Exception as exc:
            failed += 1
            print(f"[failed] {source}: {exc}")
    print(f"完成：{completed}，失败：{failed}，不支持格式跳过：{skipped}")
    if failed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
