from llmlab.testing import load_target

ex = load_target("ex04")


def test_json_tran():
    assert ex.extract_json('{"a": 1}') == {"a": 1}


def test_json_trong_fence():
    assert ex.extract_json('```json\n{"a": 1}\n```') == {"a": 1}


def test_json_lan_trong_prose():
    text = 'Đây là kết quả: {"a": {"b": 2}}. Hết.'
    assert ex.extract_json(text) == {"a": {"b": 2}}


def test_khong_co_json():
    try:
        ex.extract_json("xin chào, không có gì cả")
    except ValueError:
        return
    raise AssertionError("không có JSON phải raise ValueError")


def test_json_hong():
    try:
        ex.extract_json("{oops không phải json}")
    except ValueError:
        return
    raise AssertionError("JSON hỏng phải raise ValueError")


GOOD = {"id": 1, "text": "Mở cảnh thành phố", "duration": 4.5, "voice": "vi-VN"}


def test_shot_hop_le():
    assert ex.validate_shot(GOOD) == []
    khong_voice = {k: v for k, v in GOOD.items() if k != "voice"}
    assert ex.validate_shot(khong_voice) == [], "voice là tuỳ chọn"


def test_shot_thieu_text():
    errs = ex.validate_shot({"id": 1, "duration": 2})
    assert errs and any("text" in e for e in errs), f"nhận {errs}"


def test_shot_id_sai_kieu():
    errs = ex.validate_shot({**GOOD, "id": "1"})
    assert any("id" in e for e in errs), f"nhận {errs}"
    errs = ex.validate_shot({**GOOD, "id": True})
    assert any("id" in e for e in errs), "bool không được tính là số nguyên"


def test_shot_duration_sai():
    errs = ex.validate_shot({**GOOD, "duration": 0})
    assert any("duration" in e for e in errs), f"nhận {errs}"


def test_shot_voice_sai():
    errs = ex.validate_shot({**GOOD, "voice": 123})
    assert any("voice" in e for e in errs), f"nhận {errs}"


def test_shot_khong_phai_dict():
    assert ex.validate_shot("xyz") == ["shot phải là dict"]
