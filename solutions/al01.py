"""Lời giải mẫu al01 — Two Sum."""


def two_sum(nums, target):
    seen = {}
    for j, x in enumerate(nums):
        i = seen.get(target - x)
        if i is not None:
            return (i, j)
        seen.setdefault(x, j)  # giá trị lặp lại: giữ chỉ số đầu tiên
    return None


def count_pairs_with_sum(nums, target):
    count = {}
    total = 0
    for x in nums:
        total += count.get(target - x, 0)
        count[x] = count.get(x, 0) + 1
    return total
