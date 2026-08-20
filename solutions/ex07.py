"""Lời giải mẫu ex07 — Chunking."""

import re


def split_paragraphs(text):
    return [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]


def chunk_text(text, max_chars, overlap=0):
    if overlap < 0 or overlap >= max_chars:
        raise ValueError("cần 0 <= overlap < max_chars")
    if not text:
        return []
    chunks = []
    step = max_chars - overlap
    i = 0
    while True:
        chunks.append(text[i:i + max_chars])
        if i + max_chars >= len(text):
            break
        i += step
    return chunks


def chunk_paragraphs(text, max_chars):
    chunks, buffer = [], ""
    for p in split_paragraphs(text):
        if len(p) > max_chars:
            if buffer:
                chunks.append(buffer)
                buffer = ""
            chunks.extend(chunk_text(p, max_chars, 0))
        elif not buffer:
            buffer = p
        elif len(buffer) + 2 + len(p) <= max_chars:
            buffer += "\n\n" + p
        else:
            chunks.append(buffer)
            buffer = p
    if buffer:
        chunks.append(buffer)
    return chunks
