LEVEL = '中等'
TAGS = ['并查集', '几何']
SAMPLES = 1
MAX_N = (1001, 80000)


def size(s):
    return int(s.split()[0]), s.count('\n')


def read(s):
    lines = s.split('\n')
    n, d = map(int, lines[0].split())
    pts = [tuple(map(int, lines[k].split())) for k in range(1, n + 1)]
    ops = [line.split() for line in lines[n + 1:] if line.strip()]
    return n, d, pts, [(op[0], *(int(v) - 1 for v in op[1:])) for op in ops]


def run(s, near, need_fixed=True, link_broken=False, relay=True):
    n, d, pts, ops = read(s)
    root = list(range(n))

    def find(v):
        while root[v] != v:
            root[v] = root[root[v]]
            v = root[v]
        return v

    fixed, out = [False] * n, []
    for op in ops:
        if op[0] == 'O':
            p = op[1]
            if not fixed[p]:
                fixed[p] = True
                x, y = pts[p]
                for q in range(n):
                    if (fixed[q] or link_broken) and near((pts[q][0] - x) ** 2 + (pts[q][1] - y) ** 2, d * d):
                        root[find(q)] = find(p)
        else:
            p, q = op[1], op[2]
            if relay:
                ok = find(p) == find(q)
            else:
                ok = near((pts[q][0] - pts[p][0]) ** 2 + (pts[q][1] - pts[p][1]) ** 2, d * d)
            out.append('SUCCESS' if ok and (not need_fixed or fixed[p] and fixed[q]) else 'FAIL')
    return '\n'.join(out)


def solve(s):
    return run(s, lambda dist, lim: dist <= lim)


def wrong_strict(s):
    # Requires the distance to be strictly below d.
    return run(s, lambda dist, lim: dist < lim)


def wrong_links_broken(s):
    # On a repair, links the computer to every one in range, repaired or not.
    return run(s, lambda dist, lim: dist <= lim, link_broken=True)


def wrong_direct_only(s):
    # Answers from the distance between the two computers alone, without relaying.
    return run(s, lambda dist, lim: dist <= lim, relay=False)


def fmt(d, pts, ops):
    return f'{len(pts)} {d}\n' + ''.join(f'{x} {y}\n' for x, y in pts) + ''.join(' '.join(map(str, op)) + '\n' for op in ops)


def mixed(r, n, count, repair_share):
    ops = []
    for _ in range(count):
        if r.random() < repair_share:
            ops.append(('O', r.randint(1, n)))
        else:
            p, q = r.sample(range(1, n + 1), 2)
            ops.append(('S', p, q))
    if all(op[0] == 'O' for op in ops):
        ops[-1] = ('S', 1, 2)
    return ops


def cases(r):
    line = [(0, 1), (0, 2), (0, 3), (0, 4)]
    out = [fmt(1, line, [('O', 1), ('O', 2), ('O', 4), ('S', 1, 4), ('O', 3), ('S', 1, 4)])]
    out.append(fmt(0, [(5, 5), (5, 5)], [('S', 1, 2), ('O', 1), ('S', 1, 2), ('O', 2), ('S', 2, 1)]))
    out.append(fmt(0, [(5, 5), (5, 6)], [('O', 1), ('O', 2), ('S', 1, 2)]))
    out.append(fmt(5, [(0, 0), (3, 4), (6, 8), (10, 11)], [('O', 1), ('O', 3), ('S', 1, 3), ('O', 2), ('S', 1, 3), ('O', 4), ('S', 1, 4), ('S', 3, 4)]))
    out.append(fmt(20000, [(0, 0), (10000, 10000), (0, 10000)], [('S', 1, 2), ('O', 1), ('S', 1, 2), ('O', 2), ('S', 1, 2), ('S', 1, 3)]))
    out.append(fmt(14142, [(0, 0), (10000, 10000)], [('O', 1), ('O', 2), ('S', 1, 2)]))
    out.append(fmt(14143, [(0, 0), (10000, 10000)], [('O', 1), ('O', 2), ('O', 1), ('S', 2, 1)]))
    out.append(fmt(2, [(0, 0), (2, 0), (4, 0), (6, 0)], [('O', 1), ('O', 3), ('S', 1, 3), ('O', 4), ('S', 3, 4), ('S', 1, 4), ('O', 2), ('S', 1, 4)]))
    out.append(fmt(1, [(0, 0), (1, 0), (2, 0)], [('O', 1), ('O', 3), ('S', 1, 3), ('S', 1, 2), ('O', 1), ('S', 3, 1)]))
    for n, d, side, count, share in [(5, 3, 4, 30, 0.3), (8, 4, 8, 60, 0.3), (12, 7, 20, 100, 0.25), (30, 8, 30, 300, 0.15),
                                     (100, 22, 100, 2000, 0.08), (300, 1400, 10000, 5000, 0.08), (1001, 650, 10000, 20000, 0.08)]:
        pts = [(r.randint(0, side), r.randint(0, side)) for _ in range(n)]
        out.append(fmt(d, pts, mixed(r, n, count, share)))
    # Largest input: 1001 computers on a lattice with spacing 300, d exactly one spacing.
    pts = [(300 * (k % 32), 300 * (k // 32)) for k in range(1001)]
    out.append(fmt(300, pts, mixed(r, 1001, 80000 - 1002, 0.02)))
    order = list(range(1, 1002))
    r.shuffle(order)
    ops = []
    for p in order:
        ops.append(('O', p))
        ops += mixed(r, 1001, 77, 0)
    out.append(fmt(424, pts, ops + mixed(r, 1001, 80000 - 1002 - len(ops), 0)))
    return out
