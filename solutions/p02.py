"""Lời giải mẫu p02 — Danh sách: lát cắt & comprehension."""


def binh_phuong(nums):
    return [x * x for x in nums]


def loc_chan(nums):
    return [x for x in nums if x % 2 == 0]


def n_cuoi(items, n):
    if n <= 0:
        return []
    return items[-n:]


def cap_lien_ke(items):
    return list(zip(items, items[1:]))
