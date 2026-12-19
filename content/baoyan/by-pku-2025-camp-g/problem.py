LEVEL = '困难'
TAGS = ['树状数组', '逆序对', '坐标变换']
SAMPLES = 2
MAX_N = (200000, 10 ** 9)


def points(s):
    v = s.split()
    n = int(v[0])
    return list(map(int, v[1:2 * n + 1:2])), list(map(int, v[2:2 * n + 2:2]))


def size(s):
    xs, ys = points(s)
    return len(xs), max(xs + ys)


def steep(xs, ys, ties_down=False):
    # Pairs with |dy| > |dx|. With u = x + y and v = x - y that is du * dv < 0:
    # sorted by u, the pairs whose u strictly rises while v strictly falls.
    n = len(xs)
    rank = {v: k + 1 for k, v in enumerate(sorted({x - y for x, y in zip(xs, ys)}))}
    order = sorted((x + y, y - x if ties_down else x - y) for x, y in zip(xs, ys))
    tree = [0] * (len(rank) + 1)
    top = len(rank)
    not_above = 0
    for u, v in order:
        i = k = rank[-v if ties_down else v]
        while i:
            not_above += tree[i]
            i &= i - 1
        while k <= top:
            tree[k] += 1
            k += k & -k
    # not_above: pairs in sorted order whose v does not fall.
    return n * (n - 1) // 2 - not_above


def solve(s):
    xs, ys = points(s)
    n = len(xs)
    return str(n * (n - 1) // 2 - steep(xs, ys))


def wrong_ties_sorted_down(s):
    # Among points on the same anti-diagonal the larger x - y comes first, so pairs of slope -1 count as too steep.
    xs, ys = points(s)
    n = len(xs)
    return str(n * (n - 1) // 2 - steep(xs, ys, True))


def wrong_int_overflow(s):
    # Keeps the count in a signed 32-bit integer.
    xs, ys = points(s)
    n = len(xs)
    total = n * (n - 1) // 2 - steep(xs, ys)
    return str((total + 2 ** 31) % 2 ** 32 - 2 ** 31)


def wrong_distinct_points(s):
    # Removes repeated points first, losing the pairs that involve copies.
    xs, ys = points(s)
    pts = sorted(set(zip(xs, ys)))
    n = len(pts)
    return str(n * (n - 1) // 2 - steep([p[0] for p in pts], [p[1] for p in pts]))


def fmt(pts):
    return f'{len(pts)}\n' + ''.join(f'{x} {y}\n' for x, y in pts)


def cases(r):
    top = 10 ** 9
    out = [fmt([(0, 0), (1, 1), (1, 0), (0, 1)]), fmt([(0, 0), (0, 0), (1, 1), (1, 2)])]
    out.append(fmt([(5, 5)]))
    out.append(fmt([(3, 3), (3, 3)]))
    out.append(fmt([(3, 3), (3, 4)]))
    out.append(fmt([(0, 0), (top, top)]))
    out.append(fmt([(0, top), (top, 0), (0, 0), (top, top), (top // 2, top // 2)]))
    out.append(fmt([(2, 0), (1, 1), (0, 2), (3, 3), (4, 4), (2, 5), (2, 9)]))
    for n, span in [(8, 3), (30, 5), (200, 12), (1000, 30), (1000, top)]:
        out.append(fmt([(r.randint(0, span), r.randint(0, span)) for _ in range(n)]))
    # Many points on shared diagonals and anti-diagonals.
    out.append(fmt([(k % 50, (k * 7) % 50) for k in range(2000)]))
    out.append(fmt([(top - k, k) for k in range(1500)] + [(k, k) for k in range(1500)]))
    out.append(fmt([(r.randint(0, top), r.randint(0, top)) for _ in range(20000)]))
    out.append(fmt([(r.randint(0, 999), r.randint(0, 999)) for _ in range(100000)]))
    # Full size; small coordinates keep the file under 1 MB.
    out.append(fmt([(r.randint(0, 99), r.randint(0, 9)) for _ in range(200000)]))
    return out
