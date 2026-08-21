"""Lời giải mẫu p01 — Biến, hàm, chuỗi, điều kiện."""


def chao(ten):
    return f"Xin chào, {ten}!"


def phan_loai(diem):
    if diem >= 8:
        return "gioi"
    elif diem >= 6.5:
        return "kha"
    elif diem >= 5:
        return "trung binh"
    else:
        return "yeu"


def dem_tu(cau):
    return len(cau.split())


def rut_gon(text, n):
    if len(text) <= n:
        return text
    return text[:n] + "…"
