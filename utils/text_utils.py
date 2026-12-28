"""文本归一化。"""
import re


def normalize_text(text: str) -> str:
    return text.replace("\r\n", "\n").replace("\r", "\n").strip()


def clean_mark(value: str) -> str:
    return re.sub(r"^[-\s*]+", "", value).strip()


def split_csv(value: str) -> list[str]:
    return [part.strip() for part in re.split(r"[,，]", value) if part.strip()]
