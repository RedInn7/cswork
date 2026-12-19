LEVEL = '简单'
TAGS = ['矩阵', '模拟']
SAMPLES = 1
MAX_N = (100, 100)


def read(s):
    t = s.split()
    n, m = int(t[0]), int(t[1])
    return [t[2 + k * m:2 + (k + 1) * m] for k in range(n)]


def count(g):
    land = sum(row.count('1') for row in g)
    across = sum(a == b == '1' for row in g for a, b in zip(row, row[1:]))
    down = sum(a == b == '1' for up, low in zip(g, g[1:]) for a, b in zip(up, low))
    return land, across + down


def solve(s):
    land, pairs = count(read(s))
    return str(4 * land - 2 * pairs)


def wrong_ignores_map_edge(s):
    # Only counts sides next to a 0 inside the map, missing sides on the map border.
    g = read(s)
    n, m = len(g), len(g[0])
    total = 0
    for a in range(n):
        for b in range(m):
            if g[a][b] == '1':
                for x, y in ((a - 1, b), (a + 1, b), (a, b - 1), (a, b + 1)):
                    total += 0 <= x < n and 0 <= y < m and g[x][y] == '0'
    return str(total)


def wrong_shared_once(s):
    # Removes one side per adjacent pair instead of two.
    land, pairs = count(read(s))
    return str(4 * land - pairs)


def fmt(g):
    return f'{len(g)} {len(g[0])}\n' + ''.join(' '.join(map(str, row)) + '\n' for row in g)


def island(r, n, m, want, box=None):
    # Grows a connected blob, then turns enclosed water into land so there is no lake.
    top, left, high, wide = box or (0, 0, n, m)
    g = [[0] * m for _ in range(n)]
    a, b = r.randrange(top, top + high), r.randrange(left, left + wide)
    g[a][b] = 1
    edge = [(a, b)]
    made = 1
    while made < want and edge:
        a, b = edge[r.randrange(len(edge))]
        free = [(x, y) for x, y in ((a - 1, b), (a + 1, b), (a, b - 1), (a, b + 1))
                if top <= x < top + high and left <= y < left + wide and not g[x][y]]
        if not free:
            edge.remove((a, b))
            continue
        x, y = r.choice(free)
        g[x][y] = 1
        edge.append((x, y))
        made += 1
    open_sea = [[False] * (m + 2) for _ in range(n + 2)]
    open_sea[0][0] = True
    stack = [(0, 0)]
    while stack:
        a, b = stack.pop()
        for x, y in ((a - 1, b), (a + 1, b), (a, b - 1), (a, b + 1)):
            if 0 <= x < n + 2 and 0 <= y < m + 2 and not open_sea[x][y] and not (1 <= x <= n and 1 <= y <= m and g[x - 1][y - 1]):
                open_sea[x][y] = True
                stack.append((x, y))
    return [[0 if open_sea[a + 1][b + 1] else 1 for b in range(m)] for a in range(n)]


def cases(r):
    out = [fmt([[1, 1, 1, 0], [0, 1, 0, 0], [1, 1, 0, 0]])]
    out += [fmt(g) for g in ([[1]], [[0, 1, 0]], [[1, 1]], [[1], [1], [1]], [[0, 0, 0], [0, 1, 0], [0, 0, 0]],
                             [[1, 1], [1, 1]], [[0, 1, 0], [1, 1, 1], [0, 1, 0]], [[1, 0, 1], [1, 0, 1], [1, 1, 1]])]
    out.append(fmt(island(r, 6, 7, 12)))
    out.append(fmt(island(r, 10, 10, 30, (2, 2, 6, 6))))
    out.append(fmt(island(r, 1, 100, 40)))
    out.append(fmt(island(r, 100, 1, 100)))
    out.append(fmt(island(r, 40, 60, 700)))
    out.append(fmt(island(r, 100, 100, 3000, (10, 10, 80, 80))))
    out.append(fmt(island(r, 100, 100, 6000)))
    out.append(fmt([[1] * 100 for _ in range(100)]))
    # A comb: a spine with long teeth, many sides and few shared ones.
    out.append(fmt([[1 if b % 2 == 0 or a == 0 else 0 for b in range(100)] for a in range(100)]))
    return out
