"""Nạp module bài tập cho các file test.

Mặc định nạp file bài tập trong modules/. Đặt biến môi trường
LLMLAB_USE_SOLUTIONS=1 (hoặc chạy learn.py với cờ --solutions) để nạp
lời giải mẫu trong solutions/ — dùng để kiểm tra chính hệ thống bài tập.
"""

import importlib.util
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load_target(ex_id: str):
    """Nạp và trả về module của bài tập ex_id (ví dụ "ex07")."""
    if os.environ.get("LLMLAB_USE_SOLUTIONS") == "1":
        path = ROOT / "solutions" / f"{ex_id}.py"
        if not path.exists():
            raise FileNotFoundError(f"Không có lời giải mẫu cho {ex_id}: {path}")
    else:
        matches = sorted((ROOT / "modules").glob(f"*/{ex_id}_*.py"))
        if not matches:
            raise FileNotFoundError(f"Không tìm thấy bài tập {ex_id} trong modules/")
        path = matches[0]

    spec = importlib.util.spec_from_file_location(f"_llmlab_target_{ex_id}", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module
