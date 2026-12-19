import heapq

LEVEL = '困难'
TAGS = ['图论', '最短路', 'K 短路', '堆']
SAMPLES = 1
MAX_N = (1000, 100000, 1000)


def read(s):
    t = list(map(int, s.split()))
    n, m = t[0], t[1]
    return n, [tuple(t[k:k + 3]) for k in range(2, 2 + 3 * m, 3)], t[2 + 3 * m], t[3 + 3 * m], t[4 + 3 * m]


def size(s):
    n, roads, _, _, k = read(s)
    return n, len(roads), k


def merge(a, b):
    # Persistent leftist heap of (cost, station the road leads to, left, right, rank).
    if a is None:
        return b
    if b is None:
        return a
    if b[0] < a[0]:
        a, b = b, a
    left, right = a[2], merge(a[3], b)
    if left is None or left[4] < right[4]:
        left, right = right, left
    return a[0], a[1], left, right, (right[4] if right else 0) + 1


def kth(n, roads, start, goal, k, count_staying=False):
    # Every route is the shortest-path tree plus a sequence of detour roads (Eppstein).
    inf = float('inf')
    into = [[] for _ in range(n + 1)]
    for e, (a, b, w) in enumerate(roads):
        into[b].append((a, w, e))
    h, via = [inf] * (n + 1), [-1] * (n + 1)
    h[goal] = 0
    queue, order = [(0, goal)], []
    while queue:
        d, v = heapq.heappop(queue)
        if d > h[v]:
            continue
        order.append(v)
        for a, w, e in into[v]:
            if d + w < h[a]:
                h[a], via[a] = d + w, e
                heapq.heappush(queue, (d + w, a))
    if h[start] == inf:
        return -1
    if start == goal and not count_staying:
        k += 1
    if k == 1:
        return h[start]
    detours = [[] for _ in range(n + 1)]
    for e, (a, b, w) in enumerate(roads):
        if h[a] < inf and h[b] < inf and via[a] != e:
            detours[a].append((w + h[b] - h[a], b))
    heap = [None] * (n + 1)
    for v in order:
        chain = None
        for cost, b in sorted(detours[v], reverse=True):
            chain = (cost, b, chain, None, 1)
        heap[v] = merge(chain, heap[roads[via[v]][1]]) if v != goal else chain
    found, tick = 1, 0
    queue = [(h[start] + heap[start][0], 0, heap[start])] if heap[start] else []
    while queue:
        length, _, node = heapq.heappop(queue)
        found += 1
        if found == k:
            return length
        for other, base in ((node[2], length - node[0]), (node[3], length - node[0]), (heap[node[1]], length)):
            if other:
                tick += 1
                heapq.heappush(queue, (base + other[0], tick, other))
    return -1


def solve(s):
    return str(kth(*read(s)))


def wrong_staying_counts(s):
    # When S = T, counts staying put (length 0) as the shortest route.
    return str(kth(*read(s), count_staying=True))


def wrong_two_way(s):
    # Treats the roads as two-way.
    n, roads, start, goal, k = read(s)
    return str(kth(n, roads + [(b, a, w) for a, b, w in roads], start, goal, k))


def wrong_matrix(s):
    # Stores the roads in an adjacency matrix and keeps only the shortest road between two stations.
    n, roads, start, goal, k = read(s)
    best = {}
    for a, b, w in roads:
        best[a, b] = min(w, best.get((a, b), w))
    return str(kth(n, [(a, b, w) for (a, b), w in best.items()], start, goal, k))


def fmt(n, roads, start, goal, k):
    return f'{n} {len(roads)}\n' + ''.join(f'{a} {b} {w}\n' for a, b, w in roads) + f'{start} {goal} {k}\n'


def graph(r, n, m, top, forward=False):
    roads = []
    for _ in range(m):
        a, b = r.randint(1, n), r.randint(1, n)
        if forward:
            if a == b:
                continue
            a, b = min(a, b), max(a, b)
        roads.append((a, b, r.randint(1, top)))
    return roads


def cases(r):
    out = [fmt(2, [(1, 2, 5), (2, 1, 4)], 1, 2, 2)]
    out.append(fmt(1, [], 1, 1, 1))
    out.append(fmt(1, [(1, 1, 7)], 1, 1, 3))
    out.append(fmt(2, [(1, 2, 5)], 1, 2, 1))
    out.append(fmt(2, [(1, 2, 5)], 1, 2, 2))
    out.append(fmt(2, [(1, 2, 5)], 2, 1, 1))
    out.append(fmt(2, [(1, 2, 5), (2, 1, 4)], 1, 1, 1))
    out.append(fmt(2, [(1, 2, 5), (2, 1, 4)], 2, 2, 4))
    out.append(fmt(3, [(1, 2, 3), (1, 2, 3), (1, 2, 8), (2, 3, 1)], 1, 3, 2))
    out.append(fmt(3, [(1, 2, 3), (1, 2, 3), (1, 2, 8), (2, 3, 1)], 1, 3, 3))
    out.append(fmt(3, [(1, 2, 3), (1, 2, 3), (1, 2, 8), (2, 3, 1)], 1, 3, 4))
    out.append(fmt(4, [(1, 2, 1), (2, 4, 1), (1, 3, 1), (3, 4, 1), (1, 4, 2), (4, 4, 10)], 1, 4, 5))
    out.append(fmt(3, [(1, 2, 2), (2, 3, 2), (3, 2, 1)], 1, 3, 1000))
    out.append(fmt(4, [(1, 2, 100), (2, 3, 100), (3, 4, 100), (4, 1, 100)], 1, 1, 1000))
    out.append(fmt(5, [(1, 2, 1), (2, 3, 1), (4, 5, 1), (5, 4, 1)], 1, 4, 1))
    for n, m, top, k, forward in [(3, 5, 3, 6, False), (4, 9, 5, 10, False), (5, 10, 2, 6, True), (6, 14, 9, 15, False),
                                  (8, 24, 4, 40, True), (10, 30, 100, 30, False), (10, 40, 3, 1000, False), (30, 150, 10, 500, True),
                                  (50, 200, 100, 200, False), (100, 2000, 100, 1000, False), (200, 600, 5, 700, False),
                                  (1000, 3000, 100, 1000, False), (1000, 20000, 100, 999, True)]:
        out.append(fmt(n, graph(r, n, m, top, forward), 1 if forward else r.randint(1, n), n if forward else r.randint(1, n), k))
    out.append(fmt(1000, graph(r, 1000, 3000, 100), 17, 17, 1000))
    out.append(fmt(1000, graph(r, 1000, 60000, 100), 1, 1000, 1000))
    out.append(fmt(1000, [(v, v + 1, 1 + v % 100) for v in range(1, 1000)] + [(v, v + 2, 3 + v % 7) for v in range(1, 999)]
                   + [(1000, 1, 100), (1000, 1, 100)], 1, 1000, 1000))
    out.append(fmt(99, graph(r, 99, 100000, 9), 5, 77, 1000))
    out.append(fmt(90, graph(r, 90, 100000, 100), 90, 90, 1000))
    return out
