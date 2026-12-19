LEVEL = '中等'
TAGS = ['最短路', '枚举', '图论']
SAMPLES = 1
MAX_N = 100


def parse(s):
    t = list(map(int, s.split()))
    m, n = t[0], t[1]
    at = 2
    price, rank, subs = [0] * (n + 1), [0] * (n + 1), [[] for _ in range(n + 1)]
    for i in range(1, n + 1):
        price[i], rank[i], x = t[at:at + 3]
        at += 3
        for _ in range(x):
            subs[i].append((t[at], t[at + 1]))
            at += 2
    return m, n, price, rank, subs


def size(s):
    return int(s.split()[1])


def cheapest(n, price, subs, usable, edge_ok=lambda i, t: True):
    # Shortest path from a virtual source; dist[i] is the least cost of getting good i.
    dist = [price[i] if usable[i] else None for i in range(n + 1)]
    done = [False] * (n + 1)
    into = [[] for _ in range(n + 1)]
    for i in range(1, n + 1):
        for t, v in subs[i]:
            if usable[i] and usable[t] and edge_ok(i, t):
                into[t].append((i, v))
    while True:
        u = min((i for i in range(1, n + 1) if usable[i] and not done[i]), key=lambda i: dist[i], default=None)
        if u is None:
            return dist[1]
        done[u] = True
        for i, v in into[u]:
            if dist[u] + v < dist[i]:
                dist[i] = dist[u] + v


def solve(s):
    m, n, price, rank, subs = parse(s)
    best = price[1]
    for lo in range(rank[1] - m, rank[1] + 1):
        usable = [i > 0 and lo <= rank[i] <= lo + m for i in range(n + 1)]
        best = min(best, cheapest(n, price, subs, usable))
    return str(best)


def wrong_adjacent_only(s):
    # Checks the rank gap only between the two owners of each single trade.
    m, n, price, rank, subs = parse(s)
    usable = [i > 0 for i in range(n + 1)]
    return str(cheapest(n, price, subs, usable, lambda i, t: abs(rank[i] - rank[t]) <= m))


def wrong_against_chief(s):
    # Compares every owner only with the owner of good 1, allowing a spread of 2M.
    m, n, price, rank, subs = parse(s)
    usable = [i > 0 and abs(rank[i] - rank[1]) <= m for i in range(n + 1)]
    return str(cheapest(n, price, subs, usable))


def wrong_no_ranks(s):
    # Ignores ranks altogether.
    m, n, price, rank, subs = parse(s)
    return str(cheapest(n, price, subs, [i > 0 for i in range(n + 1)]))


def fmt(m, goods):
    rows = [f'{m} {len(goods)}']
    for p, l, subs in goods:
        rows.append(f'{p} {l} {len(subs)}')
        rows += [f'{t} {v}' for t, v in subs]
    return '\n'.join(rows) + '\n'


def cases(r):
    def rand(n, m, top, spread, deg, cheap=False):
        goods = []
        for i in range(1, n + 1):
            others = [j for j in range(1, n + 1) if j != i]
            ts = r.sample(others, min(len(others), r.randint(0, deg)))
            p = r.randint(top // 2, top) if cheap and i <= n // 2 else r.randint(0, top)
            vmax = max(1, top // 20) if cheap else top
            goods.append((p, r.randint(1, spread), [(t, r.randint(0, vmax)) for t in ts]))
        return fmt(m, goods)

    out = [fmt(1, [(10000, 3, [(2, 8000), (3, 5000)]), (1000, 2, [(4, 200)]), (3000, 2, [(4, 200)]), (50, 2, [])])]
    out.append(fmt(0, [(7, 5, [])]))
    # A chain 1 <- 2 <- 3 with ranks 3, 5, 7: each neighbouring pair fits, the whole chain does not.
    out.append(fmt(2, [(1000, 3, [(2, 100)]), (500, 5, [(3, 10)]), (5, 7, []), (20, 1, [])]))
    # Ranks 3, 5, 1: both are within 2 of the first owner but not of each other.
    out.append(fmt(2, [(1000, 3, [(2, 100)]), (500, 5, [(3, 10)]), (5, 1, []), (20, 1, [])]))
    out.append(fmt(2, [(1000, 3, [(2, 100), (4, 300)]), (500, 5, []), (1, 1, []), (400, 1, [(3, 0)])]))
    # A cycle of trade-ins and zero prices.
    out.append(fmt(5, [(100, 1, [(2, 0)]), (100, 2, [(3, 0)]), (100, 3, [(1, 0), (4, 0)]), (0, 9, [])]))
    out.append(fmt(0, [(900, 4, [(2, 1), (3, 2)]), (1, 5, []), (10, 4, [(2, 0)])]))
    for n, m, spread in [(5, 1, 4), (6, 2, 6), (8, 1, 5), (8, 3, 9), (10, 2, 7), (12, 0, 3)]:
        out.append(rand(n, m, 1000, spread, 3, True))
    for n, m, spread in [(40, 3, 12), (60, 10, 40), (100, 5, 20), (100, 30, 100), (30, 2, 6), (50, 4, 11), (80, 8, 20), (100, 3, 8)]:
        out.append(rand(n, m, 10000, spread, 6, True))
    out.append(rand(100, 100, 10000, 100, 99))
    out.append(rand(100, 20, 10000, 100, 99, True))
    return out
