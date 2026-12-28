from pathlib import Path

from common.config.settings import PROJECT_ROOT


def load_prompt(name: str, **values) -> str:
    path = PROJECT_ROOT / "common" / "prompt" / f"{name}.prompt"
    return path.read_text(encoding="utf-8").format(**values)
