"""Lời giải mẫu al13 — Đồ thị."""

from collections import deque


def build_adj(n, edges, directed=False):
    adj = {i: [] for i in range(n)}
    for u, v in edges:
        adj[u].append(v)
        if not directed:
            adj[v].append(u)
    return adj


def count_components(n, edges):
    adj = build_adj(n, edges)
    visited = [False] * n
    components = 0

    for start in range(n):
        if visited[start]:
            continue
        components += 1
        visited[start] = True
        stack = [start]                    # stack tường minh, không đệ quy
        while stack:
            node = stack.pop()
            for neighbor in adj[node]:
                if not visited[neighbor]:
                    visited[neighbor] = True
                    stack.append(neighbor)
    return components


def can_finish(n, prerequisites):
    adj = {i: [] for i in range(n)}
    indeg = [0] * n
    for a, b in prerequisites:            # phải học b trước a -> cạnh b -> a
        adj[b].append(a)
        indeg[a] += 1

    queue = deque(i for i in range(n) if indeg[i] == 0)
    taken = 0
    while queue:
        node = queue.popleft()
        taken += 1
        for nxt in adj[node]:
            indeg[nxt] -= 1
            if indeg[nxt] == 0:
                queue.append(nxt)
    return taken == n
