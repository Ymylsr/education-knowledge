from pathlib import Path

import pytest

from common.exceptions.errors import UnsupportedFileTypeError
from processor.import_processor.nodes.node_entry import detect_content_type
from utils.file_utils import validate_source_file


def test_only_pdf_and_md(tmp_path: Path):
    pdf = tmp_path / "a.PDF"
    md = tmp_path / "b.md"
    txt = tmp_path / "c.docx"
    pdf.write_bytes(b"%PDF-test")
    md.write_text("# 标题", encoding="utf-8")
    txt.write_text("内容", encoding="utf-8")
    assert validate_source_file(pdf) == pdf
    assert validate_source_file(md) == md
    with pytest.raises(UnsupportedFileTypeError, match="文件类型不匹配"):
        validate_source_file(txt)


def test_content_type_detection():
    assert detect_content_type(Path("课程介绍.md")) == "course_intro"
    assert detect_content_type(Path("题目资料.md")) == "question"
    assert detect_content_type(Path("数据", "项目文档", "掌柜智库", "全景.md")) == "project_doc"
    assert detect_content_type(Path("课程文档", "Python.md")) == "course_doc"
