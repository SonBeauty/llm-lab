"""Lời giải mẫu al02 — Xử lý chuỗi."""


def reverse_words(s):
    return " ".join(reversed(s.split()))


def is_palindrome_sach(s):
    chars = [c.lower() for c in s if c.isalnum()]
    return chars == chars[::-1]


def run_length_encode(s):
    out = []
    i = 0
    while i < len(s):
        j = i
        while j < len(s) and s[j] == s[i]:
            j += 1
        out.append(s[i] if j - i == 1 else f"{s[i]}{j - i}")
        i = j
    return "".join(out)
