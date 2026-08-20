"""Lời giải mẫu al14 — DP cơ bản."""


def fib(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def climb_stairs(n):
    a, b = 1, 1                    # cách(0) = cách(1) = 1
    for _ in range(n):
        a, b = b, a + b
    return a


def house_robber(nums):
    rob, skip = 0, 0
    for money in nums:
        rob, skip = skip + money, max(rob, skip)
    return max(rob, skip)
