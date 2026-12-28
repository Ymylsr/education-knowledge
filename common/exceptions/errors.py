"""可预期的业务异常。"""


class EducationError(Exception):
    """项目异常基类。"""


class UnsupportedFileTypeError(EducationError):
    """文件类型不匹配。"""


class ContentParseError(EducationError):
    """内容解析失败。"""


class StorageError(EducationError):
    """持久化失败。"""


class ExternalServiceError(EducationError):
    """外部模型或中间件调用失败。"""
