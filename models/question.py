"""题目结构化模型与练习模式脱敏。"""
from dataclasses import asdict, dataclass, field


@dataclass
class Question:
    bank_name: str
    bank_code: str
    question_code: str
    question_type: str
    stem: str
    options: list[str] = field(default_factory=list)
    answer: str = ""
    explanation: str = ""
    course_code: str = ""
    course_name: str = ""
    source_file: str = ""
    source_path: str = ""
    raw_text: str = ""

    def to_dict(self, mode: str = "detail") -> dict:
        data = asdict(self)
        data.pop("raw_text", None)
        if mode == "practice":
            data["answer"] = ""
            data["explanation"] = ""
            data["answer_hidden"] = True
        else:
            data["answer_hidden"] = False
        return data
