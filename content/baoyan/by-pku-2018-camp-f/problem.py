from collections import deque

LEVEL = '中等'
TAGS = ['图论', '最短路', '0-1 广搜']
SAMPLES = 1
MAX_N = 100


def read(s):
    lines = s.split('\n')
    n, a, b = map(int, lines[0].split())
    return n, a, b, [[]] + [list(map(int, lines[i].split()))[1:] for i in range(1, n + 1)]


def shortest(n, a, b, out):
    dist = [None] * (n + 1)
    dist[a] = 0
    queue = deque([a])
    while queue:
        v = queue.popleft()
        for k, u in enumerate(out[v]):
            d = dist[v] + (k > 0)
            if dist[u] is None or d < dist[u]:
                dist[u] = d
                if k:
                    queue.append(u)
                else:
                    queue.appendleft(u)
    return -1 if dist[b] is None else dist[b]


def solve(s):
    return str(shortest(*read(s)))


def wrong_level_search(s):
    # Ordinary breadth-first search: keeps the cost of the first arrival.
    n, a, b, out = read(s)
    dist = [None] * (n + 1)
    dist[a] = 0
    queue = deque([a])
    while queue:
        v = queue.popleft()
        for k, u in enumerate(out[v]):
            if dist[u] is None:
                dist[u] = dist[v] + (k > 0)
                queue.append(u)
    return str(-1 if dist[b] is None else dist[b])


def wrong_two_way(s):
    # Treats rails as usable in both directions (a reverse trip costs one change).
    n, a, b, out = read(s)
    both = [list(row) for row in out]
    for v in range(1, n + 1):
        for u in out[v]:
            if v not in both[u]:
                both[u].append(v)
    return str(shortest(n, a, b, both))


def fmt(n, a, b, out):
    return f'{n} {a} {b}\n' + ''.join(' '.join(map(str, [len(row)] + row)) + '\n' for row in out[1:])


def cases(r):
    def rand(n, lo, hi):
        out = [[]]
        for v in range(1, n + 1):
            others = [u for u in range(1, n + 1) if u != v]
            out.append(r.sample(others, r.randint(min(lo, n - 1), min(hi, n - 1))))
        return out

    res = [fmt(3, 2, 1, [[], [2, 3], [3, 1], [1, 2]])]
    res.append(fmt(2, 1, 1, [[], [2], []]))
    res.append(fmt(2, 1, 2, [[], [], [1]]))
    res.append(fmt(2, 2, 1, [[], [], [1]]))
    res.append(fmt(3, 1, 3, [[], [2, 3], [3], []]))
    res.append(fmt(4, 1, 4, [[], [2, 3], [3], [4], []]))
    res.append(fmt(5, 1, 5, [[], [2, 3, 4], [5], [1, 5], [3], [1]]))
    # A long free chain against a direct rail that needs one change.
    n = 100
    chain = [[]] + [[v + 1] for v in range(1, n)] + [[]]
    chain[1] = [2, n]
    res.append(fmt(n, 1, n, chain))
    # Every hop along the only route needs a change.
    dead = [[]] + [[1 if v > 1 else 2, v + 1] if v < n else [1] for v in range(1, n + 1)]
    dead[1] = [2]
    res.append(fmt(n, 1, n, dead))
    for n, lo, hi in [(5, 0, 2), (6, 1, 3), (8, 0, 3), (10, 1, 2), (20, 0, 2), (30, 1, 3), (50, 0, 2), (100, 0, 2), (100, 1, 3), (100, 2, 5), (100, 50, 99), (100, 99, 99)]:
        a, b = r.sample(range(1, n + 1), 2)
        res.append(fmt(n, a, b, rand(n, lo, hi)))
    for _ in range(4):
        n = 100
        order = r.sample(range(1, n + 1), n)
        out = [[] for _ in range(n + 1)]
        for k in range(n - 1):
            nxt = [order[k + 1]] + r.sample(order[k + 1:], min(2, n - k - 1))
            out[order[k]] = r.sample(sorted(set(nxt)), len(set(nxt)))
        res.append(fmt(n, order[0], order[r.randint(n // 2, n - 1)], out))
    return res
