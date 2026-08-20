"""ex12 — Vòng lặp agent: lõi của mọi framework agent.

Giao ước với LLM (test dùng LLM giả, xem llmlab/fakes.py):
  llm(messages) trả về MỘT trong hai dict:
    {"type": "tool_call", "name": "<tên tool>", "arguments": {...}}
    {"type": "final", "content": "<câu trả lời cuối>"}

    py learn.py run ex12
"""

TITLE = "Vòng lặp agent + tools"
HINTS = [
    "Khung: messages = [{'role': 'user', 'content': user_input}]; "
    "for _ in range(max_steps): decision = llm(messages); ...",
    "Nhánh tool_call: tra tools[name]; không có -> result = "
    "\"LỖI: không có tool tên '<name>'\"; tool ném exception e -> "
    "result = f'LỖI: {e}'; chạy ổn -> result = str(kết_quả).",
    "Sau khi có result: steps.append({'tool':…, 'arguments':…, 'result':…}) và "
    "messages.append({'role': 'user', 'content': f'KẾT QUẢ từ {name}: {result}'}) "
    "— rồi vòng lặp tiếp tục. Hết max_steps chưa final -> raise RuntimeError.",
]


def run_agent(llm, tools: dict, user_input: str, max_steps: int = 5) -> dict:
    """Chạy agent cho tới khi LLM trả lời cuối cùng.

    tools: dict {tên: hàm}; gọi hàm bằng tools[name](**arguments).

    Luật bắt buộc:
      - Tool không tồn tại  -> result = "LỖI: không có tool tên '<name>'"
        (KHÔNG raise — đưa lỗi lại cho model tự sửa).
      - Tool ném exception  -> result = "LỖI: <nội dung exception>" (không raise).
      - Mỗi lần gọi tool: ghi {"tool", "arguments", "result"} vào steps, và
        thêm message {"role": "user", "content": "KẾT QUẢ từ <name>: <result>"}
        vào hội thoại để model thấy ở vòng sau.
      - Quá max_steps lần gọi llm mà chưa có "final" -> raise RuntimeError.

    Trả về {"answer": <content của final>, "steps": steps}.
    """
    # TODO: cài hàm này
    raise NotImplementedError
