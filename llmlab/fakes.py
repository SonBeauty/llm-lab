"""LLM giả cho test offline — không cần API key, kết quả xác định."""

import copy


class ScriptedLLM:
    """Trả về lần lượt các phản hồi định sẵn, ghi lại input của từng lần gọi.

    Dùng để test code RAG/agent mà không gọi API thật:

        llm = ScriptedLLM(["câu trả lời 1", "câu trả lời 2"])
        llm("prompt bất kỳ")   # -> "câu trả lời 1"
        llm.calls              # -> input của từng lần gọi (bản sao)
    """

    def __init__(self, responses):
        self.responses = list(responses)
        self.calls = []

    def __call__(self, prompt_or_messages):
        self.calls.append(copy.deepcopy(prompt_or_messages))
        if not self.responses:
            raise AssertionError("ScriptedLLM đã hết kịch bản trả lời")
        return self.responses.pop(0)
