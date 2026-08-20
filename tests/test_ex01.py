from llmlab.testing import load_target

ex = load_target("ex01")


def test_count_pairs_co_ban():
    out = ex.count_pairs(["a", "b", "a", "b"])
    assert out == {("a", "b"): 2, ("b", "a"): 1}, f"nhận {out}"


def test_count_pairs_mot_token():
    assert ex.count_pairs(["x"]) == {}


def test_merge_pair():
    out = ex.merge_pair(["a", "b", "c", "a", "b"], ("a", "b"))
    assert out == ["ab", "c", "ab"], f"nhận {out}"


def test_merge_pair_khong_chong_lan():
    out = ex.merge_pair(["a", "a", "a"], ("a", "a"))
    assert out == ["aa", "a"], f"nhận {out}"


def test_bpe_train_banana():
    # "banana banana": (a,n) và (n,a) cùng 4 lần -> chọn (a,n) vì nhỏ hơn theo từ điển
    out = ex.bpe_train("banana banana", 2)
    assert out == [("a", "n"), ("an", "a")], f"nhận {out}"


def test_bpe_train_dung_som():
    # "abc" chỉ gộp được 2 lần rồi hết cặp -> dừng sớm dù xin 10 lần
    out = ex.bpe_train("abc", 10)
    assert out == [("a", "b"), ("ab", "c")], f"nhận {out}"
