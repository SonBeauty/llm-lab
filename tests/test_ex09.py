import os
import tempfile

from llmlab.testing import load_target

ex = load_target("ex09")


def _store():
    s = ex.VectorStore()
    s.add("doc_a", [1.0, 0.0], {"loai": "hrm"})
    s.add("doc_b", [0.0, 1.0], {"loai": "video"})
    s.add("doc_c", [0.7, 0.7], {"loai": "hrm"})
    return s


def test_len():
    assert len(_store()) == 3


def test_trung_id():
    s = _store()
    try:
        s.add("doc_a", [1, 1])
    except ValueError:
        return
    raise AssertionError("id trùng phải raise ValueError")


def test_search_thu_tu():
    out = _store().search([1.0, 0.0], k=2)
    assert [r[0] for r in out] == ["doc_a", "doc_c"], f"nhận {out}"
    assert out[0][1] > out[1][1]


def test_search_tra_metadata():
    out = _store().search([1.0, 0.0], k=1)
    assert out[0][2] == {"loai": "hrm"}


def test_search_filter():
    out = _store().search([0.0, 1.0], k=3, filter_fn=lambda m: m and m["loai"] == "hrm")
    assert [r[0] for r in out] == ["doc_c", "doc_a"], f"nhận {out}"


def test_save_load():
    s = _store()
    path = os.path.join(tempfile.gettempdir(), "llmlab_test_store.json")
    try:
        s.save(path)
        s2 = ex.VectorStore.load(path)
        assert len(s2) == 3
        assert [r[0] for r in s2.search([1.0, 0.0], k=2)] == ["doc_a", "doc_c"]
        assert s2.search([1.0, 0.0], k=1)[0][2] == {"loai": "hrm"}
    finally:
        if os.path.exists(path):
            os.remove(path)
