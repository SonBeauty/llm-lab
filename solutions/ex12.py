"""Lời giải mẫu ex12 — Vòng lặp agent."""


def run_agent(llm, tools, user_input, max_steps=5):
    messages = [{"role": "user", "content": user_input}]
    steps = []
    for _ in range(max_steps):
        decision = llm(messages)
        if decision["type"] == "final":
            return {"answer": decision["content"], "steps": steps}

        name = decision["name"]
        arguments = decision.get("arguments", {})
        if name not in tools:
            result = f"LỖI: không có tool tên '{name}'"
        else:
            try:
                result = str(tools[name](**arguments))
            except Exception as e:
                result = f"LỖI: {e}"

        steps.append({"tool": name, "arguments": arguments, "result": result})
        messages.append({"role": "user", "content": f"KẾT QUẢ từ {name}: {result}"})

    raise RuntimeError(f"agent vượt quá {max_steps} bước mà chưa trả lời xong")
