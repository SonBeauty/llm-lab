from llmlab.testing import load_target

ex = load_target("ex07")


def test_split_paragraphs():
    assert ex.split_paragraphs("A\n\nB\n\n\n\nC\n") == ["A", "B", "C"]


def test_chunk_text_khong_overlap():
    chunks = ex.chunk_text("abcdefghij", 4, 0)
    assert chunks == ["abcd", "efgh", "ij"], f"nhận {chunks}"
    assert "".join(chunks) == "abcdefghij", "không được mất nội dung"


def test_chunk_text_co_overlap():
    chunks = ex.chunk_text("abcdefghij", 4, 2)
    assert chunks == ["abcd", "cdef", "efgh", "ghij"], f"nhận {chunks}"
    for truoc, sau in zip(chunks, chunks[1:]):
        assert truoc[-2:] == sau[:2], "mép các chunk phải chồng nhau đúng overlap"


def test_chunk_text_rong():
    assert ex.chunk_text("", 4, 0) == []


def test_chunk_text_overlap_khong_hop_le():
    try:
        ex.chunk_text("abcdef", 4, 4)
    except ValueError:
        return
    raise AssertionError("overlap >= max_chars phải raise ValueError")


def test_chunk_paragraphs():
    text = "aaaa\n\nbb\n\n" + "c" * 20
    chunks = ex.chunk_paragraphs(text, 10)
    assert chunks == ["aaaa\n\nbb", "c" * 10, "c" * 10], f"nhận {chunks}"
    assert all(len(c) <= 10 for c in chunks)
