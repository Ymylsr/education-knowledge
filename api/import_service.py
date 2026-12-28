"""教育知识导入 FastAPI 服务。"""
from pathlib import Path

from fastapi import BackgroundTasks, FastAPI, File, Form, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse, RedirectResponse
from pydantic import BaseModel

from common.config.settings import PROJECT_ROOT, settings
from common.exceptions.errors import UnsupportedFileTypeError
from common.logging.logger import logger
from processor.import_processor.main_graph import run_import
from services.import_task_service import import_task_service
from utils.file_utils import SUPPORTED_SUFFIXES, validate_source_file

app = FastAPI(title="教育知识库导入服务", version="0.1.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])


class PathImportRequest(BaseModel):
    source_path: str
    content_type: str = ""


@app.exception_handler(UnsupportedFileTypeError)
async def unsupported_file(_, exc):
    return JSONResponse(status_code=415, content={"detail": str(exc)})


@app.get("/", include_in_schema=False)
def index():
    return RedirectResponse(url="/import.html")


@app.get("/health")
def health():
    return {"status": "ok", "supported_types": sorted(SUPPORTED_SUFFIXES)}


@app.post("/import")
async def upload_import(background: BackgroundTasks, file: UploadFile = File(...), content_type: str = Form("")):
    filename = Path(file.filename or "").name
    if Path(filename).suffix.lower() not in SUPPORTED_SUFFIXES:
        raise HTTPException(status_code=415, detail="文件类型不匹配：仅支持 PDF、MD")
    task_id = import_task_service.create(filename, content_type)
    upload_dir = settings.output_root / "uploads" / task_id
    upload_dir.mkdir(parents=True, exist_ok=True)
    target = upload_dir / filename
    size = 0
    try:
        with target.open("wb") as stream:
            while block := await file.read(1024 * 1024):
                size += len(block)
                if size > settings.import_max_file_mb * 1024 * 1024:
                    raise HTTPException(status_code=413, detail=f"文件超过 {settings.import_max_file_mb} MB 限制")
                stream.write(block)
    except Exception:
        target.unlink(missing_ok=True)
        import_task_service.update(task_id, "failed", errors=["上传失败或文件过大"])
        raise
    background.add_task(run_import, task_id, str(target), content_type, filename)
    return {"code": 0, "task_id": task_id, "status": "pending"}


@app.post("/import/path")
def import_path(request: PathImportRequest, background: BackgroundTasks):
    try:
        source = validate_source_file(request.source_path)
    except UnsupportedFileTypeError as exc:
        raise HTTPException(status_code=415, detail=str(exc)) from exc
    except (FileNotFoundError, ValueError) as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    task_id = import_task_service.create(source.name, request.content_type, str(source))
    background.add_task(run_import, task_id, str(source), request.content_type, source.name)
    return {"code": 0, "task_id": task_id, "status": "pending"}


@app.get("/import/status/{task_id}")
def import_status(task_id: str):
    task = import_task_service.get(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="导入任务不存在")
    return task


@app.get("/import.html", include_in_schema=False)
def import_page():
    return FileResponse(PROJECT_ROOT / "page" / "import.html")
