"""导入任务持久化。"""
from models.task import TaskStatus
from repositories.mongo_repository import mongo_repository
from utils.id_utils import new_id


class ImportTaskService:
    def create(self, filename: str, content_type: str, source_path: str = "") -> str:
        task_id = new_id()
        mongo_repository.update_task(task_id, TaskStatus.PENDING, filename=filename, content_type=content_type, source_path=source_path, chunk_count=0, warnings=[], errors=[])
        return task_id

    def update(self, task_id: str, status: str, **fields) -> None:
        mongo_repository.update_task(task_id, status, **fields)

    def event(self, task_id: str, node: str, status: str, detail: str = "") -> None:
        mongo_repository.append_task_event(task_id, node, status, detail)

    def get(self, task_id: str) -> dict:
        return mongo_repository.get_task(task_id)


import_task_service = ImportTaskService()
