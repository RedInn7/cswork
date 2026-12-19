LEVEL = '中等'
TAGS = ['图论', '最小生成树', '并查集']
SAMPLES = 1
MAX_N = (50, 5000)


def nets(s):
    t = list(map(int, s.split()))
    out, i = [], 0
    while t[i]:
        p, m = t[i], t[i + 1]
        i += 2
        out.append((p, [tuple(t[i + 3 * k:i + 3 * k + 3]) for k in range(m)]))
        i += 3 * m
    return out


def size(s):
    sets = nets(s)
    return max(p for p, _ in sets), max(len(e) for _, e in sets)


def kruskal(p, edges):
    root = list(range(p + 1))

    def find(x):
        while root[x] != x:
            root[x] = root[root[x]]
            x = root[x]
        return x

    total = 0
    for u, v, w in sorted(edges, key=lambda e: e[2]):
        a, b = find(u), find(v)
        if a != b:
            root[a] = b
            total += w
    return total


def prim(p, cost):
    far = float('inf')
    dist = [far] * (p + 1)
    dist[1], done, total = 0, [False] * (p + 1), 0
    for _ in range(p):
        u = min((k for k in range(1, p + 1) if not done[k]), key=lambda k: dist[k])
        done[u] = True
        total += dist[u]
        for v in range(1, p + 1):
            if not done[v] and cost[u][v] < dist[v]:
                dist[v] = cost[u][v]
    return total


def solve(s):
    return '\n'.join(str(kruskal(p, e)) for p, e in nets(s))


def wrong_last_route_wins(s):
    # Adjacency matrix where a later route between the same rooms overwrites an earlier one.
    out = []
    for p, edges in nets(s):
        cost = [[float('inf')] * (p + 1) for _ in range(p + 1)]
        for u, v, w in edges:
            cost[u][v] = cost[v][u] = w
        out.append(str(prim(p, cost)))
    return '\n'.join(out)


def wrong_shortest_routes(s):
    # Adds up the P - 1 shortest routes without checking for cycles.
    return '\n'.join(str(sum(sorted(w for _, _, w in e)[:p - 1])) for p, e in nets(s))


def wrong_first_set(s):
    # Answers the first data set only.
    p, e = nets(s)[0]
    return str(kruskal(p, e))


def wrong_directed(s):
    # Prim on a matrix filled in one direction only: a route written as "v u" is not seen from u.
    out = []
    for p, edges in nets(s):
        cost = [[101] * (p + 1) for _ in range(p + 1)]
        for u, v, w in edges:
            cost[u][v] = min(cost[u][v], w)
        out.append(str(prim(p, cost)))
    return '\n'.join(out)


def fmt(sets):
    return '\n\n'.join('\n'.join([f'{p} {len(e)}'] + [f'{u} {v} {w}' for u, v, w in e]) for p, e in sets) + '\n0\n'


def cases(r):
    def net(p, m, top=100):
        # A random spanning tree first, so the routes always connect everything.
        order = r.sample(range(1, p + 1), p)
        edges = [(order[r.randrange(k)], order[k], r.randint(1, top)) for k in range(1, p)]
        while len(edges) < m:
            u, v = r.sample(range(1, p + 1), 2)
            edges.append((u, v, r.randint(1, top)))
        r.shuffle(edges)
        return p, [(v, u, w) if r.random() < 0.5 else (u, v, w) for u, v, w in edges]

    sample = [(1, []), (2, [(1, 2, 37), (2, 1, 17), (1, 2, 68)]),
              (3, [(1, 2, 19), (2, 3, 11), (3, 1, 7), (1, 3, 5), (2, 3, 89), (3, 1, 91), (1, 2, 32)]),
              (5, [(1, 2, 5), (2, 3, 7), (2, 4, 8), (4, 5, 11), (3, 5, 10), (1, 5, 6), (4, 2, 12)])]
    out = [fmt(sample)]
    out.append(fmt([(1, [])]))
    out.append(fmt([(2, [(2, 1, 100)])]))
    out.append(fmt([(2, [(1, 2, 3), (1, 2, 9)]), (3, [(1, 2, 1), (2, 3, 1), (3, 1, 1)])]))
    out.append(fmt([(4, [(1, 2, 1), (2, 3, 1), (1, 3, 1), (3, 4, 50)])]))
    out.append(fmt([net(r.randint(2, 6), r.randint(5, 12), 10) for _ in range(10)]))
    out.append(fmt([net(r.randint(5, 12), r.randint(12, 40), 20) for _ in range(8)]))
    out.append(fmt([net(50, 49)]))
    out.append(fmt([net(50, 49, 1), net(50, 300, 2), net(1, 0), net(30, 200)]))
    out.append(fmt([net(50, 1225), net(40, 1000, 5)]))
    out.append(fmt([(50, [(k, k + 1, 100) for k in range(1, 50)])]))
    out.append(fmt([net(50, 5000)] + [net(r.randint(2, 50), r.randint(50, 600)) for _ in range(9)]))
    out.append(fmt([net(8, 5000, 100), net(50, 5000, 100)]))
    return out
