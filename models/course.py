"""课程结构化数据模型。"""
from dataclasses import asdict, dataclass, field


@dataclass
class Course:
    series_name: str
    series_code: str
    course_name: str
    course_code: str
    description: str = ""
    category: str = ""
    audience: list[str] = field(default_factory=list)
    objectives: list[str] = field(default_factory=list)
    grades: list[str] = field(default_factory=list)
    lesson_count: int = 0
    hours: float = 0.0
    project_practice: str = ""
    prerequisites: str = ""
    source_file: str = ""
    source_path: str = ""
    raw_text: str = ""

    def to_dict(self) -> dict:
        return asdict(self)
