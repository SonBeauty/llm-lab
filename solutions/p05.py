"""Lời giải mẫu p05 — None, ngoại lệ, kiểm tra kiểu."""

import math


def lay(d, khoa, mac_dinh):
    if khoa in d:
        return d[khoa]
    return mac_dinh


def chia_an_toan(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return None


def tong_so(items):
    tong = 0
    for x in items:
        if isinstance(x, bool):
            continue
        if isinstance(x, (int, float)):
            tong += x
    return tong


def can(x):
    if x < 0:
        raise ValueError(f"không lấy được căn của số âm: {x}")
    return math.sqrt(x)
