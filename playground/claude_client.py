"""Helper gọi Claude cho playground — dùng SDK chính thức `anthropic`.

Cài đặt và cấu hình (chỉ cần cho playground, phần bài tập không cần):

    py -m pip install anthropic
    setx ANTHROPIC_API_KEY "sk-ant-..."   # rồi mở terminal mới

Có bật sẵn server-side refusal fallback: nếu claude-opus-5 từ chối vì lý do
an toàn, request tự chạy lại trên claude-opus-4-8 trong cùng một lần gọi.
"""

import sys

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

try:
    import anthropic
except ImportError:
    print("Thiếu SDK. Cài bằng:  py -m pip install anthropic")
    sys.exit(1)

MODEL = "claude-opus-5"

client = anthropic.Anthropic()


def stream_reply(messages, system=None, echo=True):
    """Gọi Claude (stream), in dần ra màn hình nếu echo, trả về text đầy đủ."""
    kwargs = dict(
        model=MODEL,
        max_tokens=16000,
        betas=["server-side-fallback-2026-06-01"],
        fallbacks=[{"model": "claude-opus-4-8"}],
        messages=messages,
    )
    if system:
        kwargs["system"] = system

    try:
        with client.beta.messages.stream(**kwargs) as stream:
            for text in stream.text_stream:
                if echo:
                    print(text, end="", flush=True)
            if echo:
                print()
            message = stream.get_final_message()
    except anthropic.AuthenticationError:
        print("\nAPI key không hợp lệ hoặc chưa đặt. Đặt biến môi trường "
              "ANTHROPIC_API_KEY rồi mở terminal mới.")
        sys.exit(1)
    except anthropic.RateLimitError as e:
        retry_after = e.response.headers.get("retry-after", "60")
        print(f"\nBị giới hạn tốc độ. Thử lại sau {retry_after}s.")
        sys.exit(1)
    except anthropic.APIStatusError as e:
        print(f"\nLỗi API ({e.status_code}): {e.message}")
        sys.exit(1)
    except anthropic.APIConnectionError:
        print("\nLỗi mạng — kiểm tra kết nối internet.")
        sys.exit(1)

    if message.stop_reason == "refusal":
        print("\n(Model từ chối trả lời yêu cầu này vì lý do an toàn.)")

    return "".join(b.text for b in message.content if b.type == "text")
