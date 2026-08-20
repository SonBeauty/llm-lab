"""Demo 1 — Chat với Claude qua API: thấy tận mắt messages + system prompt.

Đây là kiến thức module 02 chạy trên API thật: bạn tự quản lý lịch sử hội
thoại (API không có bộ nhớ) và tự đặt system prompt.

    py playground\\demo_chat.py
"""

from claude_client import stream_reply

SYSTEM = (
    "Bạn là trợ lý lập trình, trả lời bằng tiếng Việt, ngắn gọn, "
    "có ví dụ code khi phù hợp."
)


def main():
    print("Chat với Claude (gõ 'thoat' để dừng)\n")
    history = []
    while True:
        try:
            user_input = input("Bạn: ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if not user_input or user_input.lower() in ("thoat", "thoát", "exit", "quit"):
            break

        history.append({"role": "user", "content": user_input})
        print("Claude: ", end="", flush=True)
        answer = stream_reply(history, system=SYSTEM)
        history.append({"role": "assistant", "content": answer})
        print()


if __name__ == "__main__":
    main()
