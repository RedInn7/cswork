import math

LEVEL = '中等'
TAGS = ['最小生成树', '几何']
SAMPLES = 1
MAX_N = (5, 500)


def read(s):
    t = list(map(int, s.split()))
    tests, k = [], 1
    for _ in range(t[0]):
        sat, p = t[k], t[k + 1]
        tests.append((sat, [(t[k + 2 + 2 * j], t[k + 3 + 2 * j]) for j in range(p)]))
        k += 2 + 2 * p
    return tests


def size(s):
    tests = read(s)
    return len(tests), max(len(pts) for _, pts in tests)


def tree_edges(pts):
    # Prim on the complete graph; returns the squared lengths of the tree edges, longest first.
    n = len(pts)
    best = [float('inf')] * n
    best[0] = 0
    used = [False] * n
    edges = []
    for _ in range(n):
        v = min((k for k in range(n) if not used[k]), key=best.__getitem__)
        used[v] = True
        edges.append(best[v])
        x, y = pts[v]
        for k in range(n):
            if not used[k]:
                d = (pts[k][0] - x) ** 2 + (pts[k][1] - y) ** 2
                if d < best[k]:
                    best[k] = d
    return sorted(edges[1:], reverse=True)


def solve(s):
    return '\n'.join('%.2f' % math.sqrt(tree_edges(pts)[sat - 1]) for sat, pts in read(s))


def wrong_no_satellite(s):
    # Ignores the satellite channels and reports the longest tree edge.
    return '\n'.join('%.2f' % math.sqrt(tree_edges(pts)[0]) for _, pts in read(s))


def wrong_drops_s_edges(s):
    # Deletes S tree edges instead of S - 1.
    return '\n'.join('%.2f' % math.sqrt((tree_edges(pts) + [0])[sat]) for sat, pts in read(s))


def wrong_truncates(s):
    # Cuts the answer off after two decimals instead of rounding.
    return '\n'.join('%.2f' % (math.floor(math.sqrt(tree_edges(pts)[sat - 1]) * 100) / 100) for sat, pts in read(s))


def fmt(tests):
    return f'{len(tests)}\n' + ''.join(f'{sat} {len(pts)}\n' + ''.join(f'{x} {y}\n' for x, y in pts) for sat, pts in tests)


def cloud(r, p, side):
    return [(r.randint(0, side), r.randint(0, side)) for _ in range(p)]


def cases(r):
    out = [fmt([(2, [(0, 100), (0, 300), (0, 600), (150, 750)])])]
    out.append(fmt([(1, [(0, 0), (10000, 10000)])]))
    out.append(fmt([(1, [(3, 3), (3, 3)]), (1, [(0, 0), (1, 1)])]))
    out.append(fmt([(1, [(0, 100), (0, 300), (0, 600), (150, 750)]), (3, [(0, 100), (0, 300), (0, 600), (150, 750)])]))
    out.append(fmt([(2, [(0, 0), (0, 0), (7, 0)]), (2, [(0, 0), (1, 2), (5, 5)])]))
    out.append(fmt([(2, [(0, 0), (1, 0), (2, 0), (100, 0), (101, 0), (102, 0)]), (3, [(0, 0), (1, 0), (2, 0), (100, 0), (101, 0), (102, 0)])]))
    out.append(fmt([(4, [(0, 0), (0, 10), (10, 0), (10, 10), (5, 5)])]))
    out.append(fmt([(1, cloud(r, 6, 10)), (2, cloud(r, 6, 10)), (5, cloud(r, 6, 10)), (3, cloud(r, 9, 3)), (2, cloud(r, 12, 50))]))
    out.append(fmt([(r.randint(1, 20), cloud(r, 60, 200)) for _ in range(5)]))
    out.append(fmt([(100, cloud(r, 101, 10000)), (99, cloud(r, 100, 10000)), (100, cloud(r, 300, 500))]))
    out.append(fmt([(1, cloud(r, 500, 10000)), (2, cloud(r, 500, 10000)), (37, cloud(r, 500, 10000)),
                    (100, cloud(r, 500, 10000)), (100, cloud(r, 500, 40))]))
    out.append(fmt([(50, [(20 * (k % 25), 20 * (k // 25)) for k in range(500)]), (1, [(0, 20 * k) for k in range(500)]),
                    (100, [(k * k % 10001, 20 * k) for k in range(500)]), (10, [(7, 7)] * 500),
                    (3, [(0, 0)] * 250 + [(10000, 10000)] * 250)]))
    return out
