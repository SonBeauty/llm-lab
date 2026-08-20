import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from llmlab.fakes import ScriptedLLM
from llmlab.testing import load_target

ex = load_target("ex12")

TOOLS = {
    "cong": lambda a, b: a + b,
    "no_tung": lambda: (_ for _ in ()).throw(RuntimeError("hỏng nặng")),
}


def test_goi_tool_roi_tra_loi():
    llm = ScriptedLLM([
        {"type": "tool_call", "name": "cong", "arguments": {"a": 2, "b": 3}},
        {"type": "final", "content": "Kết quả là 5"},
    ])
    out = ex.run_agent(llm, TOOLS, "2 + 3 bằng mấy?")
    assert out["answer"] == "Kết quả là 5"
    assert len(out["steps"]) == 1
    assert out["steps"][0]["tool"] == "cong"
    assert out["steps"][0]["result"] == "5"


def test_model_thay_ket_qua_tool():
    llm = ScriptedLLM([
        {"type": "tool_call", "name": "cong", "arguments": {"a": 2, "b": 3}},
        {"type": "final", "content": "xong"},
    ])
    ex.run_agent(llm, TOOLS, "tính đi")
    # lần gọi llm thứ 2 phải thấy message chứa kết quả tool
    messages_lan_2 = llm.calls[1]
    assert any("KẾT QUẢ" in m["content"] and "5" in m["content"]
               for m in messages_lan_2), f"nhận {messages_lan_2}"


def test_tool_khong_ton_tai():
    llm = ScriptedLLM([
        {"type": "tool_call", "name": "bay", "arguments": {}},
        {"type": "final", "content": "thôi vậy"},
    ])
    out = ex.run_agent(llm, TOOLS, "bay lên")
    assert out["answer"] == "thôi vậy"
    assert out["steps"][0]["result"] == "LỖI: không có tool tên 'bay'"


def test_tool_nem_exception():
    llm = ScriptedLLM([
        {"type": "tool_call", "name": "no_tung", "arguments": {}},
        {"type": "final", "content": "tool hỏng rồi"},
    ])
    out = ex.run_agent(llm, TOOLS, "chạy thử")
    assert out["steps"][0]["result"].startswith("LỖI:"), f"nhận {out['steps'][0]}"
    assert "hỏng nặng" in out["steps"][0]["result"]


def test_qua_max_steps():
    llm = ScriptedLLM([
        {"type": "tool_call", "name": "cong", "arguments": {"a": 1, "b": 1}}
    ] * 10)
    try:
        ex.run_agent(llm, TOOLS, "lặp mãi", max_steps=3)
    except RuntimeError:
        return
    raise AssertionError("quá max_steps phải raise RuntimeError")
