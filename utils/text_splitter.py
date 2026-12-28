"""轻量字符切分：优先在自然边界截断，避免加载不必要的原生 ML 依赖。"""


def split_text(text: str, chunk_size: int = 600, chunk_overlap: int = 50) -> list[str]:
    if chunk_size <= 0:
        raise ValueError("chunk_size 必须大于 0")
    if chunk_overlap < 0 or chunk_overlap >= chunk_size:
        raise ValueError("chunk_overlap 必须大于等于 0 且小于 chunk_size")
    text = text.strip()
    if not text:
        return []
    separators = ["\n\n", "\n", "。", "！", "？", "；", " "]
    pieces: list[str] = []
    start = 0
    while start < len(text):
        end = min(start + chunk_size, len(text))
        if end < len(text):
            candidates = []
            for separator in separators:
                position = text.rfind(separator, start + chunk_size // 2, end)
                if position > start:
                    candidates.append((position, len(separator)))
            if candidates:
                position, separator_length = max(candidates, key=lambda item: item[0])
                end = position + separator_length
        piece = text[start:end].strip()
        if piece:
            pieces.append(piece)
        if end >= len(text):
            break
        start = max(end - chunk_overlap, start + 1)
    return pieces
