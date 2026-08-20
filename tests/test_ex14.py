import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from llmlab.fakes import ScriptedLLM
from llmlab.testing import load_target

ex = load_target("ex14")

VARIANTS_TEXT = "Nghỉ phép năm mấy ngày?\n\nChính sách ngày phép ra sao?\n"


def test_cau_goc_dung_dau():
    llm = ScriptedLLM([VARIANTS_TEXT])
    out = ex.generate_query_variants("Có mấy ngày phép?", llm, n=3)
    assert out == ["Có mấy ngày phép?",
                   "Nghỉ phép năm mấy ngày?",
                   "Chính sách ngày phép ra sao?"], f"nhận {out}"


def test_goi_llm_dung_mot_lan():
    llm = ScriptedLLM([VARIANTS_TEXT])
    ex.generate_query_variants("Có mấy ngày phép?", llm, n=3)
    assert len(llm.calls) == 1, f"llm phải được gọi đúng 1 lần, nhận {len(llm.calls)}"
    assert "Có mấy ngày phép?" in llm.calls[0], "prompt phải chứa câu hỏi gốc"


def test_cat_con_n_phan_tu():
    llm = ScriptedLLM([VARIANTS_TEXT])
    out = ex.generate_query_variants("Có mấy ngày phép?", llm, n=2)
    assert out == ["Có mấy ngày phép?", "Nghỉ phép năm mấy ngày?"], f"nhận {out}"


def test_khu_trung_lap_va_dong_rong():
    llm = ScriptedLLM(["Có mấy ngày phép?\n\n   \nCách hỏi khác\nCách hỏi khác\n"])
    out = ex.generate_query_variants("Có mấy ngày phép?", llm, n=5)
    assert out == ["Có mấy ngày phép?", "Cách hỏi khác"], f"nhận {out}"


# ------------------------------------------------------------ multi_query

CHUNKS = {c["id"]: c for c in [
    {"id": "A", "text": "chunk A"},
    {"id": "B", "text": "chunk B"},
    {"id": "C", "text": "chunk C"},
]}


def _retriever(bang_theo_cau_hoi, default=()):
    """Retriever giả: trả list chunk theo bảng id định sẵn cho từng câu hỏi."""
    def retriever(question, k):
        ids = bang_theo_cau_hoi.get(question, default)
        return [CHUNKS[i] for i in ids][:k]
    return retriever


def test_rrf_uu_tien_chunk_xuat_hien_o_nhieu_bang():
    llm = ScriptedLLM(["hỏi cách 2"])
    retriever = _retriever({"gốc": ["A", "B"], "hỏi cách 2": ["B", "C"]})
    out = ex.multi_query_retrieve("gốc", llm, retriever, k=3, n=2)
    assert [c["id"] for c in out] == ["B", "A", "C"], (
        f"nhận {[c['id'] for c in out]} — B có mặt ở cả 2 bảng nên phải đứng đầu")


def test_tra_ve_chunk_dict_khong_phai_id():
    llm = ScriptedLLM(["hỏi cách 2"])
    retriever = _retriever({"gốc": ["A"], "hỏi cách 2": ["A"]})
    out = ex.multi_query_retrieve("gốc", llm, retriever, k=3, n=2)
    assert out == [CHUNKS["A"]], f"nhận {out}"


def test_cat_con_k_chunk():
    llm = ScriptedLLM(["hỏi cách 2"])
    retriever = _retriever({"gốc": ["A", "B", "C"], "hỏi cách 2": ["C"]})
    out = ex.multi_query_retrieve("gốc", llm, retriever, k=2, n=2)
    assert len(out) == 2, f"nhận {len(out)} chunk, phải đúng k=2"


def test_khong_tim_thay_gi():
    llm = ScriptedLLM(["hỏi cách 2"])
    retriever = _retriever({}, default=())
    out = ex.multi_query_retrieve("gốc", llm, retriever, k=3, n=2)
    assert out == [], f"nhận {out}"
