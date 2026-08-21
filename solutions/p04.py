"""Lời giải mẫu p04 — enumerate, zip, set."""


def tong_don(nums):
    ket_qua = []
    tong = 0
    for x in nums:
        tong += x
        ket_qua.append(tong)
    return ket_qua


def vi_tri_lon_nhat(nums):
    if not nums:
        return -1
    vi_tri = 0
    for i, x in enumerate(nums):
        if x > nums[vi_tri]:
            vi_tri = i
    return vi_tri


def ghep(a, b):
    return list(zip(a, b))


def chung(a, b):
    return sorted(set(a) & set(b))
