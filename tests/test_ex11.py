import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from llmlab.fakes import ScriptedLLM
from llmlab.testing import load_target

ex = load_target("ex11")

CHUNKS = [
    {"id": "hrm-01", "text": "Nhân viên có 12 ngày phép năm.", "source": "quy_che.md"},
    {"id": "hrm-02", "text": "Lương tháng 13 trả vào cuối năm.", "source": "luong.md"},
    {"id": "hrm-03", "text": "Làm việc từ xa tối đa 2 ngày mỗi tuần.", "source": "remote.md"},
]


def test_prompt_chua_du_thanh_phan():
    prompt = ex.build_rag_prompt("Có lương tháng 13 không?", CHUNKS)
    for c in CHUNKS:
        assert c["text"] in prompt, f"prompt thiếu nội dung chunk {c['id']}"
        assert c["source"] in prompt, f"prompt thiếu nguồn của chunk {c['id']}"
    assert "[1]" in prompt and "[2]" in prompt and "[3]" in prompt
    assert "Có lương tháng 13 không?" in prompt
    assert "không tìm thấy" in prompt.lower(), "prompt phải có luật chống bịa"


def test_extract_citations():
    out = ex.extract_citations("Theo [1] và [3], có. Nhắc lại [1]. [9] rác.", CHUNKS)
    assert out == ["hrm-01", "hrm-03"], f"nhận {out}"


def test_extract_citations_khong_co():
    assert ex.extract_citations("Tôi không tìm thấy thông tin trong tài liệu.", CHUNKS) == []


def test_answer_question():
    llm = ScriptedLLM(["Có, lương tháng 13 trả cuối năm [2]."])
    retriever_calls = []

    def retriever(question, k):
        retriever_calls.append((question, k))
        return CHUNKS

    out = ex.answer_question("Có lương tháng 13 không?", retriever, llm, k=3)
    assert retriever_calls == [("Có lương tháng 13 không?", 3)]
    assert out["answer"] == "Có, lương tháng 13 trả cuối năm [2]."
    assert out["sources"] == ["hrm-02"], f"nhận {out['sources']}"
    assert out["chunks"] == CHUNKS
    # LLM phải được gọi bằng prompt chứa ngữ cảnh
    assert "Lương tháng 13 trả vào cuối năm." in llm.calls[0]
