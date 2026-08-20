from llmlab.testing import load_target

ex = load_target("ex03")


def test_build_khong_example():
    out = ex.build_messages("sys", [], "câu hỏi")
    assert out["system"] == "sys"
    assert out["messages"] == [{"role": "user", "content": "câu hỏi"}]


def test_build_hai_example():
    out = ex.build_messages("sys", [("u1", "a1"), ("u2", "a2")], "hỏi thật")
    roles = [m["role"] for m in out["messages"]]
    assert roles == ["user", "assistant", "user", "assistant", "user"], f"nhận {roles}"
    contents = [m["content"] for m in out["messages"]]
    assert contents == ["u1", "a1", "u2", "a2", "hỏi thật"]


def test_truncate_bo_cu_nhat():
    msgs = [{"role": "user", "content": "aaaa"},
            {"role": "assistant", "content": "bbbb"},
            {"role": "user", "content": "cc"},
            {"role": "assistant", "content": "dd"}]
    out = ex.truncate_history(msgs, 8)
    assert out == msgs[1:], f"nhận {out}"


def test_truncate_giu_message_cuoi():
    msgs = [{"role": "user", "content": "x" * 100}]
    out = ex.truncate_history(msgs, 10)
    assert out == msgs, "một mình message cuối vượt ngưỡng vẫn phải giữ"


def test_truncate_khong_sua_goc():
    msgs = [{"role": "user", "content": "aaaa"}, {"role": "user", "content": "bb"}]
    ex.truncate_history(msgs, 2)
    assert len(msgs) == 2, "không được sửa danh sách gốc"


def test_truncate_du_cho_thi_giu_nguyen():
    msgs = [{"role": "user", "content": "ab"}, {"role": "assistant", "content": "cd"}]
    assert ex.truncate_history(msgs, 100) == msgs
