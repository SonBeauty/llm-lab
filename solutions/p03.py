"""Lời giải mẫu p03 — dict & tuple."""


def dem_tan_suat(items):
    dem = {}
    for x in items:
        dem[x] = dem.get(x, 0) + 1
    return dem


def top_k(dem, k):
    xep = sorted(dem.items(), key=lambda cap: (-cap[1], cap[0]))
    return xep[:k]


def gop(a, b):
    ket_qua = dict(a)
    ket_qua.update(b)
    return ket_qua


def tach_ho_ten(full):
    phan = full.split()
    return " ".join(phan[:-1]), phan[-1]
