"""统一日志，不打印密钥与完整请求头。"""
import os
import sys
from functools import wraps
from pathlib import Path

from loguru import logger

from common.config.settings import PROJECT_ROOT

logger.remove()
if os.getenv("LOG_CONSOLE_ENABLE", "True").lower() == "true":
    logger.add(sys.stdout, level=os.getenv("LOG_LEVEL", "INFO"), enqueue=True)
if os.getenv("LOG_FILE_ENABLE", "True").lower() == "true":
    log_dir = PROJECT_ROOT / "logs"
    log_dir.mkdir(parents=True, exist_ok=True)
    logger.add(log_dir / "app_{time:YYYYMMDD}.log", rotation="00:00", retention="7 days", encoding="utf-8", enqueue=True)


def traced(name: str):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            logger.info("[{}] 开始", name)
            try:
                result = func(*args, **kwargs)
                logger.info("[{}] 完成", name)
                return result
            except Exception:
                logger.exception("[{}] 失败", name)
                raise
        return wrapper
    return decorator
