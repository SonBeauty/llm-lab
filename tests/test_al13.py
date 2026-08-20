from llmlab.testing import load_target

ex = load_target("al13")


def test_build_adj_vo_huong():
    out = ex.build_adj(3, [(0, 1)])
    assert out == {0: [1], 1: [0], 2: []}, (
        f"nhận {out} — vô hướng phải thêm cả 2 chiều, đỉnh cô lập 2 phải có list rỗng")


def test_build_adj_co_huong():
    out = ex.build_adj(3, [(0, 1), (0, 2)], directed=True)
    assert out == {0: [1, 2], 1: [], 2: []}, (
        f"nhận {out} — có hướng chỉ thêm chiều u -> v")


def test_build_adj_khong_canh():
    out = ex.build_adj(4, [])
    assert out == {0: [], 1: [], 2: [], 3: []}, (
        f"nhận {out} — phải có ĐỦ n đỉnh dù không có cạnh nào")


def test_dem_thanh_phan():
    out = ex.count_components(5, [(0, 1), (1, 2), (3, 4)])
    assert out == 2, f"nhận {out} — hai cụm: {{0,1,2}} và {{3,4}}"


def test_thanh_phan_toan_dinh_co_lap():
    out = ex.count_components(3, [])
    assert out == 3, f"nhận {out} — mỗi đỉnh cô lập là một thành phần riêng"


def test_thanh_phan_mot_khoi():
    out = ex.count_components(4, [(0, 1), (1, 2), (2, 3)])
    assert out == 1, f"nhận {out}"


def test_thanh_phan_canh_nguoc_chieu():
    # đồ thị vô hướng: (2, 0) cũng phải nối 0 với 2
    out = ex.count_components(3, [(2, 0)])
    assert out == 2, (
        f"nhận {out} — cạnh (2, 0) nối 0 và 2 thành một cụm; có vẻ bạn chỉ "
        f"loang theo một chiều")


def test_chuoi_dai_khong_tran_de_quy():
    n = 30_000
    edges = [(i, i + 1) for i in range(n - 1)]
    try:
        out = ex.count_components(n, edges)
    except RecursionError:
        raise AssertionError(
            "RecursionError trên đường đi 30.000 đỉnh — DFS đệ quy Python "
            "tràn stack; dùng stack tường minh (list) hoặc BFS")
    assert out == 1, f"nhận {out}"


def test_can_finish_hop_le():
    assert ex.can_finish(2, [(1, 0)]) is True, "học 0 rồi học 1 — phải True"
    assert ex.can_finish(3, []) is True, "không ràng buộc gì — phải True"


def test_can_finish_chu_trinh():
    assert ex.can_finish(2, [(1, 0), (0, 1)]) is False, (
        "0 chờ 1 và 1 chờ 0 — chu trình, phải False")


def test_can_finish_chu_trinh_dai():
    assert ex.can_finish(4, [(1, 0), (2, 1), (3, 2)]) is True, (
        "chuỗi 0 -> 1 -> 2 -> 3 không có chu trình — phải True")
    assert ex.can_finish(4, [(1, 0), (2, 1), (3, 2), (0, 3)]) is False, (
        "thêm (0, 3) khép thành vòng 4 đỉnh — phải False")
