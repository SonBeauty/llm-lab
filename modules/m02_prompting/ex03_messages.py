"""ex03 — Dựng hội thoại: few-shot messages và cắt bớt lịch sử.

    py learn.py run ex03
"""

TITLE = "Messages few-shot & cắt lịch sử"
HINTS = [
    "build_messages: mỗi cặp (u, a) trong examples sinh ra 2 message "
    "{'role': 'user', ...} và {'role': 'assistant', ...}, cuối cùng thêm "
    "message user chứa user_input.",
    "truncate_history: tính tổng len(m['content']); chừng nào tổng > max_chars "
    "VÀ còn nhiều hơn 1 message thì bỏ message ĐẦU danh sách.",
    "truncate_history không được sửa danh sách gốc — làm việc trên bản sao "
    "(list(messages)).",
]


def build_messages(system: str, examples: list, user_input: str) -> dict:
    """Dựng payload hội thoại kiểu few-shot.

    examples là danh sách cặp (user_text, assistant_text) — các ví dụ mẫu.
    Trả về:
        {
          "system": system,
          "messages": [
            {"role": "user", "content": u1}, {"role": "assistant", "content": a1},
            ... các cặp tiếp theo ...
            {"role": "user", "content": user_input},   # câu hỏi thật, luôn ở cuối
          ]
        }
    """
    # TODO: cài hàm này
    raise NotImplementedError


def truncate_history(messages: list, max_chars: int) -> list:
    """Cắt bớt lịch sử khi quá dài: bỏ dần message CŨ NHẤT (đầu danh sách)
    cho tới khi tổng số ký tự content <= max_chars.

    Luôn giữ lại ít nhất message CUỐI CÙNG, kể cả khi một mình nó đã vượt
    max_chars. KHÔNG sửa danh sách gốc — trả về danh sách mới.
    """
    # TODO: cài hàm này
    raise NotImplementedError
