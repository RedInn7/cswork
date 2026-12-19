import heapq

LEVEL = '中等'
TAGS = ['图', '最短路']
SAMPLES = 1
MAX_N = (2000, 1000)


def parse(s):
    v = list(map(int, s.split()))
    return v[1], [(v[k], v[k + 1], v[k + 2]) for k in range(2, 2 + 3 * v[0], 3)]


def shortest(n, edges, directed=False):
    adj = [[] for _ in range(n + 1)]
    for a, b, w in edges:
        adj[a].append((b, w))
        if not directed:
            adj[b].append((a, w))
    dist = [1 << 60] * (n + 1)
    dist[n] = 0
    heap = [(0, n)]
    while heap:
        d, v = heapq.heappop(heap)
        if d > dist[v]:
            continue
        for w, c in adj[v]:
            if d + c < dist[w]:
                dist[w] = d + c
                heapq.heappush(heap, (d + c, w))
    return dist[1]


def solve(s):
    return str(shortest(*parse(s)))


def wrong_one_way(s):
    # Stores each trail in one direction only.
    n, edges = parse(s)
    return str(min(shortest(n, edges, True), shortest(n, [(b, a, w) for a, b, w in edges], True)))


def wrong_last_edge(s):
    # An adjacency matrix where a later trail between the same landmarks overwrites an earlier one.
    n, edges = parse(s)
    keep = {}
    for a, b, w in edges:
        keep[min(a, b), max(a, b)] = w
    return str(shortest(n, [(a, b, w) for (a, b), w in keep.items()]))


def wrong_swapped_header(s):
    # Reads the first line as N then T.
    v = list(map(int, s.split()))
    n, t = v[0], v[1]
    edges = [(v[k], v[k + 1], v[k + 2]) for k in range(2, min(len(v) - 2, 2 + 3 * t), 3)]
    return str(shortest(max(n, max(max(a, b) for a, b, _ in edges)), edges))


def fmt(n, edges):
    return f'{len(edges)} {n}\n' + ''.join(f'{a} {b} {w}\n' for a, b, w in edges)


def cases(r):
    def graph(n, t, top=100, chain=False):
        # A random spanning tree keeps 1 and n connected; the rest are arbitrary trails.
        order = list(range(1, n + 1))
        r.shuffle(order)
        edges = []
        for k in range(1, n):
            other = order[k - 1] if chain else order[r.randrange(k)]
            edges.append((order[k], other, r.randint(1, top)))
        while len(edges) < t:
            a, b = r.randint(1, n), r.randint(1, n)
            edges.append((a, b, r.randint(1, top)))
        r.shuffle(edges)
        return fmt(n, [(a, b, w) if r.random() < 0.5 else (b, a, w) for a, b, w in edges])

    out = [fmt(5, [(1, 2, 20), (2, 3, 30), (3, 4, 20), (4, 5, 20), (1, 5, 100)])]
    out.append(fmt(2, [(1, 2, 7)]))
    out.append(fmt(2, [(2, 1, 100), (1, 2, 3), (2, 1, 50)]))
    out.append(fmt(2, [(1, 2, 3), (2, 2, 1), (2, 1, 9)]))
    out.append(fmt(3, [(3, 2, 1), (2, 1, 1), (1, 3, 3)]))
    out.append(fmt(4, [(2, 1, 5), (4, 3, 5), (3, 2, 5), (1, 4, 16)]))
    out.append(fmt(6, [(2, 1, 4), (3, 2, 4), (6, 3, 4), (4, 5, 1)]))
    for n, t in [(5, 8), (8, 20), (10, 9), (30, 60), (100, 150), (300, 2000)]:
        out.append(graph(n, t, r.choice((3, 10, 100))))
    out.append(graph(1000, 999, 100, True))
    out.append(graph(1000, 2000))
    out.append(graph(1000, 2000, 100, True))
    out.append(graph(40, 2000, 100))
    out.append(fmt(1000, [(k + 1, k, 100) for k in range(1, 1000)] + [(1, 1000, 100)] * 1001))
    return out
