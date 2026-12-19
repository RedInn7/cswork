LEVEL = '中等'
TAGS = ['图论', '最小生成树']
SAMPLES = 1
MAX_N = (10, 500)


def parse(s):
    v = list(map(int, s.split()))
    pos, out = 1, []
    for _ in range(v[0]):
        n = v[pos]
        pos += 1
        out.append([v[pos + i * n:pos + (i + 1) * n] for i in range(n)])
        pos += n * n
    return out


def size(s):
    g = parse(s)
    return len(g), max(map(len, g))


def longest(d):
    # Prim: the largest edge of a minimum spanning tree is the smallest possible bottleneck.
    n = len(d)
    best = d[0][:]
    used = [False] * n
    used[0] = True
    ans = 0
    for _ in range(n - 1):
        u = min((k for k in range(n) if not used[k]), key=best.__getitem__)
        used[u] = True
        ans = max(ans, best[u])
        row = d[u]
        best = [a if a < b else b for a, b in zip(best, row)]
    return ans


def solve(s):
    return '\n'.join(str(longest(d)) for d in parse(s))


def wrong_nearest(s):
    # Lets every town build the road to its nearest town; that need not connect everything.
    out = []
    for d in parse(s):
        out.append(max(min(row[j] for j in range(len(d)) if j != i) for i, row in enumerate(d)))
    return '\n'.join(map(str, out))


def wrong_dijkstra(s):
    # Mixes Prim up with Dijkstra: keys are distances from town 1 instead of single road lengths.
    out = []
    for d in parse(s):
        n = len(d)
        dist = d[0][:]
        via = [0] * n
        used = [False] * n
        used[0] = True
        ans = 0
        for _ in range(n - 1):
            u = min((k for k in range(n) if not used[k]), key=dist.__getitem__)
            used[u] = True
            ans = max(ans, d[via[u]][u])
            for k in range(n):
                if not used[k] and dist[u] + d[u][k] < dist[k]:
                    dist[k] = dist[u] + d[u][k]
                    via[k] = u
        out.append(ans)
    return '\n'.join(map(str, out))


def wrong_total(s):
    # Prints the total length of the minimum spanning tree instead of its longest road.
    out = []
    for d in parse(s):
        n = len(d)
        best = d[0][:]
        used = [False] * n
        used[0] = True
        total = 0
        for _ in range(n - 1):
            u = min((k for k in range(n) if not used[k]), key=best.__getitem__)
            used[u] = True
            total += best[u]
            best = [min(a, b) for a, b in zip(best, d[u])]
        out.append(total)
    return '\n'.join(map(str, out))


def fmt(graphs):
    return f'{len(graphs)}\n' + ''.join(
        f'{len(d)}\n' + ''.join(' '.join(map(str, row)) + '\n' for row in d) + '\n' for d in graphs)


def rand(r, n, lo, hi):
    d = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i):
            d[i][j] = d[j][i] = r.randint(lo, hi)
    return d


def clusters(r, n, k, near, far):
    # k groups: short roads inside a group, long roads between groups.
    g = [r.randrange(k) for _ in range(n)]
    d = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i):
            d[i][j] = d[j][i] = r.randint(1, near) if g[i] == g[j] else r.randint(near + 1, far)
    return d


def line(r, n, step):
    # Towns on a line at random positions (shuffled labels).
    x = sorted(r.sample(range(1, n * step), n))
    r.shuffle(x)
    return [[abs(a - b) for b in x] for a in x]


def cases(r):
    out = [fmt([[[0, 990, 692], [990, 0, 179], [692, 179, 0]]])]
    out.append(fmt([[[0, 1, 1], [1, 0, 1], [1, 1, 0]], [[0, 65536, 65536], [65536, 0, 65536], [65536, 65536, 0]],
                    [[0, 5, 9], [5, 0, 7], [9, 7, 0]]]))
    out.append(fmt([[[0, 1, 9, 9], [1, 0, 9, 9], [9, 9, 0, 1], [9, 9, 1, 0]], line(r, 5, 4), line(r, 6, 10)]))
    out.append(fmt([rand(r, r.randint(3, 8), 1, 20) for _ in range(10)]))
    out.append(fmt([clusters(r, r.randint(4, 12), r.randint(2, 3), 10, 100) for _ in range(10)]))
    out.append(fmt([line(r, r.randint(3, 40), r.randint(2, 50)) for _ in range(10)]))
    out.append(fmt([rand(r, 60, 1, 65536), clusters(r, 80, 4, 1000, 65536), line(r, 100, 600)]))
    out.append(fmt([clusters(r, 250, 5, 50, 99), line(r, 250, 3)]))
    out.append(fmt([clusters(r, 500, 3, 60, 99)]))
    out.append(fmt([line(r, 500, 3)]))
    return out
