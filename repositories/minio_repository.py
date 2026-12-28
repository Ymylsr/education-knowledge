"""MinIO 图片上传；失败由调用方降级为文本导入。"""
import json
from mimetypes import guess_type
from pathlib import Path

from minio import Minio

from common.config.settings import settings


class MinioRepository:
    def __init__(self):
        self._client = None

    @property
    def client(self):
        if self._client is None:
            self._client = Minio(settings.minio_endpoint, access_key=settings.minio_access_key, secret_key=settings.minio_secret_key, secure=settings.minio_secure)
            if not self._client.bucket_exists(settings.minio_bucket):
                self._client.make_bucket(settings.minio_bucket)
                policy = {"Version": "2012-10-17", "Statement": [{"Effect": "Allow", "Principal": {"AWS": "*"}, "Action": "s3:GetObject", "Resource": f"arn:aws:s3:::{settings.minio_bucket}/*"}]}
                self._client.set_bucket_policy(settings.minio_bucket, json.dumps(policy))
        return self._client

    def upload_image(self, source_id: str, image_path: Path) -> str:
        object_name = f"images/{source_id}/{image_path.name}"
        self.client.fput_object(settings.minio_bucket, object_name, str(image_path), content_type=guess_type(image_path.name)[0] or "application/octet-stream")
        scheme = "https" if settings.minio_secure else "http"
        return f"{scheme}://{settings.minio_endpoint}/{settings.minio_bucket}/{object_name}"


minio_repository = MinioRepository()
