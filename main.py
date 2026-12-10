"""Exact shortest-path solver (Python 3.13, standard library only).

Reads one directed graph plus queries from the only file in /input and
writes one distance per query (-1 when unreachable) to /output/<id>.out.
Dijkstra runs once per distinct query source and stops as soon as every
target asked from that source is settled.
"""
import os
from heapq import heappop, heappush


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    n, m, q = nums[0], nums[1], nums[2]
    adj = [[] for _ in range(n)]
    pos = 3
    for _ in range(m):
        adj[nums[pos]].append((nums[pos + 1], nums[pos + 2]))
        pos += 3
    answers = [0] * q
    by_source = {}
    for i in range(q):
        s = nums[pos]
        t = nums[pos + 1]
        pos += 2
        if s == t:
            answers[i] = 0
        else:
            by_source.setdefault(s, []).append((t, i))
    inf = float("inf")
    for source, queries in by_source.items():
        targets = {t for t, _ in queries}
        remaining = len(targets)
        dist = [inf] * n
        dist[source] = 0
        heap = [(0, source)]
        push = heappush
        pop = heappop
        while heap:
            d, u = pop(heap)
            if d != dist[u]:
                continue
            if u in targets:
                remaining -= 1
                if remaining == 0:
                    break
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd, v))
        for t, i in queries:
            d = dist[t]
            answers[i] = -1 if d == inf else int(d)
    return "".join(f"{answer}\n" for answer in answers)


def main():
    names = []
    if os.path.isdir("/input"):
        names = [name for name in os.listdir("/input")
                 if os.path.isfile(os.path.join("/input", name))]
    if names:
        name = names[0]
        with open(os.path.join("/input", name), "rb") as fh:
            data = fh.read()
        stem = name[:-3] if name.endswith(".in") else name
        os.makedirs("/output", exist_ok=True)
        with open(os.path.join("/output", stem + ".out"), "w") as fh:
            fh.write(solve(data))
    else:
        # Local runs only: in grading /input always holds the case file.
        import sys
        sys.stdout.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
