from pathlib import Path

from services.content_parser import parse_questions
from services.question_service import public_question


SAMPLE = """# 题目
共 1 个题库，3 个题目
## Python题库
- 题库编码: python_bank
### python_bank_q001
- **题型**: 单选题
- **题干**: 哪个关键字定义函数？
- **选项**:
A. func
B. def
C. class
- **答案**: B
- **解析**: Python 使用 def。
### python_bank_q002
- **题型**: 填空题
- **题干**: 输出使用 `____` 函数。
- **答案**: print
- **解析**: 内置输出函数。
### python_bank_q003
- **题型**: 简答题
- **题干**: 如何退出循环？
- **答案**: 使用 break。
- **解析**: break 立即退出当前循环。
"""


def test_parse_question_variants(tmp_path: Path):
    rows = parse_questions(SAMPLE, tmp_path / "题目资料.md")
    assert len(rows) == 3
    assert rows[0].options == ["A. func", "B. def", "C. class"]
    assert rows[0].answer == "B"
    assert rows[1].options == []
    assert rows[1].answer == "print"
    assert rows[2].bank_code == "python_bank"


def test_practice_hides_answer():
    data = {"stem": "问题", "answer": "B", "explanation": "解析", "raw_text": "原文"}
    practice = public_question(data, "practice")
    assert practice["answer_hidden"] is True
    assert practice["answer"] == ""
    assert practice["explanation"] == ""
    assert "raw_text" not in practice
    detail = public_question(data, "detail")
    assert detail["answer"] == "B"
    assert detail["answer_hidden"] is False
