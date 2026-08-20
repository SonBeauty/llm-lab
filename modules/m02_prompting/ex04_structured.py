"""ex04 — Structured output: bóc JSON bền bỉ và validate schema.

Bối cảnh thật: bạn nhờ model sinh danh sách shot cho video từ kịch bản,
cần từng shot là JSON đúng schema trước khi đưa vào pipeline ffmpeg.

    py learn.py run ex04
"""

import json

TITLE = "Bóc JSON bền bỉ + validate schema"
HINTS = [
    "extract_json: tìm vị trí dấu '{' đầu tiên; từ đó duyệt từng ký tự với một "
    "biến đếm depth (+1 khi gặp '{', -1 khi gặp '}'); khi depth về 0 thì cắt "
    "chuỗi và json.loads.",
    "extract_json: mọi trường hợp thất bại (không có '{', depth không về 0, "
    "json.loads lỗi) đều raise ValueError.",
    "validate_shot: chú ý bool là con của int trong Python — "
    "isinstance(True, int) là True, phải loại riêng bằng "
    "'not isinstance(x, bool)'.",
]


def extract_json(text: str) -> dict:
    """Bóc object JSON ĐẦU TIÊN ra khỏi văn bản model trả về.

    Phải xử lý được:
      - JSON trần:            '{"a": 1}'
      - JSON trong fence:     '```json\\n{"a": 1}\\n```'
      - JSON lẫn trong prose: 'Kết quả: {"a": {"b": 2}}. Xong.'
    Không tìm thấy / JSON hỏng -> raise ValueError.
    """
    # TODO: cài hàm này
    raise NotImplementedError


def validate_shot(obj) -> list:
    """Kiểm tra một shot theo schema, trả về danh sách LỖI (rỗng = hợp lệ).

    Schema:
      - "id":       bắt buộc, số nguyên (không nhận bool), >= 1
      - "text":     bắt buộc, chuỗi khác rỗng (sau khi strip)
      - "duration": bắt buộc, số (int/float, không nhận bool), > 0
      - "voice":    tuỳ chọn; nếu có phải là chuỗi khác rỗng

    Mỗi lỗi là một chuỗi mô tả CÓ CHỨA TÊN TRƯỜNG, ví dụ:
    "id phải là số nguyên >= 1". obj không phải dict -> trả về ["shot phải là dict"].
    Trường thừa ngoài schema thì bỏ qua, không tính lỗi.
    """
    # TODO: cài hàm này
    raise NotImplementedError
