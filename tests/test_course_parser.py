from pathlib import Path

from services.content_parser import parse_courses


SAMPLE = """# 课程
共 1 个课程系列

## Python基础班
- **系列编码**: python_foundation
- **描述**: 编程基础
- **课程分类**: 计算机 / Python
- **适合人群**: 在校生, 求职者
- **学习目标**: 技能提升, 求职上岸
- **适合年级**: 专科, 本科

### 课程
- **语法基础与开发环境**
  - 编码: python_foundation_m1, 课时: 8, 学时: 16.00
  - 描述: Python / 基础
  - 前置知识: 无
- **项目实践**
  - 编码: python_foundation_m2, 课时: 10, 学时: 20.00
  - 描述: 综合实践
  - 项目实战: 命令行项目
"""


def test_parse_course_hierarchy(tmp_path: Path):
    source = tmp_path / "课程介绍.md"
    courses = parse_courses(SAMPLE, source)
    assert len(courses) == 2
    assert courses[0].series_code == "python_foundation"
    assert courses[0].course_code == "python_foundation_m1"
    assert courses[0].lesson_count == 8
    assert courses[0].hours == 16
    assert courses[0].audience == ["在校生", "求职者"]
    assert courses[1].project_practice == "命令行项目"
    assert "语法基础" in courses[0].raw_text
