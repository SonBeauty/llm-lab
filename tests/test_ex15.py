from llmlab.testing import load_target

ex = load_target("ex15")

# đếm token giả, khớp với estimate_tokens nhưng không phụ thuộc lời giải
def dem(text):
    return max(1, len(text) // 4)


def chunk(cid, n_ky_tu, score):
    return {"id": cid, "text": "x" * n_ky_tu, "score": score}


def test_estimate_tokens():
    assert ex.estimate_tokens("abcdefgh") == 2
    assert ex.estimate_tokens("ab") == 1
    assert ex.estimate_tokens("") == 1, "chuỗi rỗng vẫn tính 1 token"


def test_uu_tien_diem_cao():
    chunks = [chunk("a", 40, 0.2), chunk("b", 8, 0.9)]
    out = ex.pack_context(chunks, 5, dem)
    assert [c["id"] for c in out] == ["b"], f"nhận {[c['id'] for c in out]}"


def test_giu_thu_tu_goc():
    # cả 3 đều vừa ngân sách; điểm cao nhất là "c" nhưng kết quả phải theo thứ tự gốc
    chunks = [chunk("a", 8, 0.1), chunk("b", 8, 0.5), chunk("c", 8, 0.9)]
    out = ex.pack_context(chunks, 100, dem)
    assert [c["id"] for c in out] == ["a", "b", "c"], (
        f"nhận {[c['id'] for c in out]} — kết quả phải giữ THỨ TỰ GỐC")


def test_bo_qua_chunk_qua_to_van_xet_tiep():
    # b điểm cao nhất nhưng quá khổ -> bỏ; a và c vẫn phải được nhận
    chunks = [chunk("a", 8, 0.5), chunk("b", 400, 0.9), chunk("c", 8, 0.4)]
    out = ex.pack_context(chunks, 5, dem)
    assert [c["id"] for c in out] == ["a", "c"], (
        f"nhận {[c['id'] for c in out]} — chunk quá to phải bị bỏ qua "
        f"nhưng KHÔNG được dừng vòng lặp")


def test_vua_khit_ngan_sach():
    chunks = [chunk("a", 8, 0.9), chunk("b", 8, 0.8)]   # 2 + 2 = 4 token
    out = ex.pack_context(chunks, 4, dem)
    assert [c["id"] for c in out] == ["a", "b"], f"nhận {[c['id'] for c in out]}"
    out = ex.pack_context(chunks, 3, dem)
    assert [c["id"] for c in out] == ["a"], f"nhận {[c['id'] for c in out]}"


def test_ngan_sach_khong():
    chunks = [chunk("a", 8, 0.9)]
    assert ex.pack_context(chunks, 0, dem) == []


def test_hoa_diem_giu_thu_tu_xuat_hien():
    chunks = [chunk("a", 8, 0.5), chunk("b", 8, 0.5)]
    out = ex.pack_context(chunks, 2, dem)
    assert [c["id"] for c in out] == ["a"], (
        f"nhận {[c['id'] for c in out]} — hoà điểm thì chunk xuất hiện trước được ưu tiên")


def test_khong_mutate_dau_vao():
    chunks = [chunk("a", 8, 0.1), chunk("b", 8, 0.9)]
    truoc = [c["id"] for c in chunks]
    ex.pack_context(chunks, 100, dem)
    assert [c["id"] for c in chunks] == truoc, "không được sắp xếp trực tiếp list gốc"


def test_danh_sach_rong():
    assert ex.pack_context([], 100, dem) == []
