"""MinerU PDF 转 Markdown；只解压受信任接口返回且限制路径穿越。"""
import time
import zipfile
from pathlib import Path

import requests

from common.config.settings import settings
from common.exceptions.errors import ExternalServiceError


class MinerUClient:
    def convert(self, pdf_path: Path, output_dir: Path) -> Path:
        if not settings.mineru_base_url or not settings.mineru_api_token:
            raise ExternalServiceError("MinerU 地址或令牌未配置")
        output_dir.mkdir(parents=True, exist_ok=True)
        headers = {"Authorization": f"Bearer {settings.mineru_api_token}"}
        with pdf_path.open("rb") as stream:
            response = requests.post(f"{settings.mineru_base_url}/extract/task", files={("files", (pdf_path.name, stream, "application/pdf"))}, data={"return_md": "true", "model_version": "pipeline"}, headers=headers, timeout=120)
        response.raise_for_status()
        body = response.json()
        if body.get("code") != 0:
            raise ExternalServiceError(f"MinerU 创建任务失败：{body.get('msg', '未知错误')}")
        task_id = body["data"]["task_id"]
        deadline = time.monotonic() + 1800
        while time.monotonic() < deadline:
            result = requests.get(f"{settings.mineru_base_url}/extract_results/batch-results/{task_id}", headers=headers, timeout=120)
            result.raise_for_status()
            payload = result.json()
            if payload.get("code") != 0:
                raise ExternalServiceError(f"MinerU 查询失败：{payload.get('msg', '未知错误')}")
            items = payload.get("data", {}).get("extract_result", [])
            if not items:
                time.sleep(5)
                continue
            item = items[0]
            if item.get("state") == "done":
                return self._download(item["full_zip_url"], output_dir)
            if item.get("state") == "failed":
                raise ExternalServiceError(f"MinerU 转换失败：{item.get('err_msg', '未知错误')}")
            time.sleep(5)
        raise ExternalServiceError("MinerU 转换超时")

    @staticmethod
    def _download(url: str, output_dir: Path) -> Path:
        response = requests.get(url, timeout=180)
        response.raise_for_status()
        archive = output_dir / "result.zip"
        archive.write_bytes(response.content)
        with zipfile.ZipFile(archive) as zipped:
            root = output_dir.resolve()
            for member in zipped.infolist():
                target = (output_dir / member.filename).resolve()
                if root != target and root not in target.parents:
                    raise ExternalServiceError("MinerU 压缩包包含不安全路径")
            zipped.extractall(output_dir)
        markdowns = sorted(output_dir.rglob("full.md"), key=lambda path: len(path.parts))
        if not markdowns:
            raise ExternalServiceError("MinerU 结果中未找到 full.md")
        return markdowns[0]


mineru_client = MinerUClient()
