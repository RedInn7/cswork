LEVEL = '简单'
TAGS = ['枚举', '模拟']
SAMPLES = 1
MAX_N = (50, 20)
SIDE = 1025


def read(s):
    t = list(map(int, s.split()))
    return t[0], [tuple(t[k:k + 3]) for k in range(2, 2 + 3 * t[1], 3)]


def report(gain):
    best = max(gain.values(), default=0)
    if best == 0:
        return f'{SIDE * SIDE} 0'
    return f'{sum(v == best for v in gain.values())} {best}'


def solve(s):
    d, piles = read(s)
    gain = {}
    for x, y, w in piles:
        if w:
            for a in range(max(0, x - d), min(SIDE - 1, x + d) + 1):
                for b in range(max(0, y - d), min(SIDE - 1, y + d) + 1):
                    gain[a, b] = gain.get((a, b), 0) + w
    return report(gain)


def wrong_no_clip(s):
    # Lets the bomb be dropped outside the city: the square is not cut at 0 and 1024.
    d, piles = read(s)
    gain = {}
    for x, y, w in piles:
        if w:
            for a in range(x - d, x + d + 1):
                for b in range(y - d, y + d + 1):
                    gain[a, b] = gain.get((a, b), 0) + w
    return report(gain)


def wrong_diamond(s):
    # Treats the blast as Manhattan distance at most d instead of a square.
    d, piles = read(s)
    gain = {}
    for x, y, w in piles:
        if w:
            for a in range(max(0, x - d), min(SIDE - 1, x + d) + 1):
                for b in range(max(0, y - d), min(SIDE - 1, y + d) + 1):
                    if abs(a - x) + abs(b - y) <= d:
                        gain[a, b] = gain.get((a, b), 0) + w
    return report(gain)


def wrong_drop_on_piles(s):
    # Only tries the crossings that hold garbage as drop points.
    d, piles = read(s)
    gain = {}
    for x, y, _ in piles:
        gain[x, y] = sum(w for a, b, w in piles if abs(a - x) <= d and abs(b - y) <= d)
    return report(gain)


def fmt(d, piles):
    return f'{d}\n{len(piles)}\n' + ''.join(f'{x} {y} {w}\n' for x, y, w in piles)


def scatter(r, n, lo, hi, top):
    spots = set()
    while len(spots) < n:
        spots.add((r.randint(lo, hi), r.randint(lo, hi)))
    return [(x, y, r.randint(1, top)) for x, y in sorted(spots)]


def cases(r):
    out = [fmt(1, [(4, 4, 10), (6, 6, 20)])]
    out.append(fmt(1, [(0, 0, 5)]))
    out.append(fmt(50, [(1024, 1024, 1000)]))
    out.append(fmt(3, [(0, 512, 7), (1024, 512, 7)]))
    out.append(fmt(2, [(10, 10, 0), (20, 20, 0)]))
    out.append(fmt(2, [(10, 10, 0), (500, 500, 3)]))
    out.append(fmt(1, [(5, 5, 4), (7, 5, 4), (6, 7, 4)]))
    out.append(fmt(2, [(100, 100, 9), (104, 100, 9), (102, 103, 1)]))
    out.append(fmt(50, [(0, 0, 1), (100, 100, 1), (0, 100, 1), (100, 0, 1)]))
    out.append(fmt(50, [(0, 0, 1), (101, 101, 1)]))
    out.append(fmt(10, [(3, 1020, 6), (8, 1015, 6), (1, 1024, 2)]))
    for d, n, lo, hi, top in [(1, 20, 0, 6, 9), (2, 20, 0, 8, 3), (5, 20, 1000, 1024, 1000), (7, 15, 0, 30, 1),
                              (20, 20, 480, 560, 50), (50, 20, 0, 120, 1000), (50, 20, 900, 1024, 5), (50, 20, 0, 1024, 1000),
                              (33, 20, 400, 500, 1), (50, 20, 450, 520, 1000)]:
        out.append(fmt(d, scatter(r, n, lo, hi, top)))
    out.append(fmt(50, [(x, y, 0) for x, y, _ in scatter(r, 20, 0, 1024, 1)]))
    return out
