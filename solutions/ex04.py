"""Lời giải mẫu ex04 — Bóc JSON bền bỉ + validate schema."""

import json


def extract_json(text):
    start = text.find("{")
    if start == -1:
        raise ValueError("không tìm thấy JSON trong văn bản")
    depth = 0
    for i in range(start, len(text)):
        if text[i] == "{":
            depth += 1
        elif text[i] == "}":
            depth -= 1
            if depth == 0:
                try:
                    return json.loads(text[start:i + 1])
                except json.JSONDecodeError as e:
                    raise ValueError(f"JSON hỏng: {e}") from e
    raise ValueError("ngoặc JSON không cân")


def validate_shot(obj):
    if not isinstance(obj, dict):
        return ["shot phải là dict"]
    errors = []

    id_ = obj.get("id")
    if not isinstance(id_, int) or isinstance(id_, bool) or id_ < 1:
        errors.append("id phải là số nguyên >= 1")

    text = obj.get("text")
    if not isinstance(text, str) or not text.strip():
        errors.append("text phải là chuỗi khác rỗng")

    duration = obj.get("duration")
    if not isinstance(duration, (int, float)) or isinstance(duration, bool) or duration <= 0:
        errors.append("duration phải là số > 0")

    if "voice" in obj:
        voice = obj["voice"]
        if not isinstance(voice, str) or not voice.strip():
            errors.append("voice (nếu có) phải là chuỗi khác rỗng")

    return errors
