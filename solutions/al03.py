"""Lời giải mẫu al03 — Cửa sổ trượt."""


def max_sum_k(nums, k):
    if k <= 0 or k > len(nums):
        raise ValueError("cần 0 < k <= len(nums)")

    window = sum(nums[:k])
    best = window
    for i in range(k, len(nums)):
        window += nums[i] - nums[i - k]   # thêm mép phải, bớt mép trái
        if window > best:
            best = window
    return best


def longest_unique_len(s):
    last = {}
    left = 0
    best = 0
    for right, ch in enumerate(s):
        if ch in last and last[ch] >= left:
            left = last[ch] + 1           # con trỏ trái chỉ tiến, không lùi
        last[ch] = right
        if right - left + 1 > best:
            best = right - left + 1
    return best
