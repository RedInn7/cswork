LEVEL = '中等'
TAGS = ['几何', '哈希表', '枚举']
SAMPLES = 1
MAX_N = (15, 1000)


def groups(s):
    t = list(map(int, s.split()))
    pos, out = 0, []
    while t[pos]:
        n = t[pos]
        out.append([(t[pos + 1 + 2 * k], t[pos + 2 + 2 * k]) for k in range(n)])
        pos += 2 * n + 1
    return out


def size(s):
    g = groups(s)
    return len(g), max(map(len, g))


def count(pts, width=1 << 18):
    # A point is the key x * width + y. Turning the whole set by -90 degrees about p maps s to the
    # q for which s = p + rot(q - p); the q that are points are the sides p -> q worth checking.
    # The fourth corner r = q + rot(q - p) is q + far[q] plus a term of p, and q -> r is one to one.
    have = {x * width + y for x, y in pts}
    far = {x * width + y: x * width + y + x - y * width for x, y in pts}
    turned = [y * width - x for x, y in pts]
    found = -len(pts)  # q = p always passes
    for x, y in pts:
        shift, back = (x - y) * width + x + y, y * width - x
        sides = have.intersection(map(shift.__add__, turned))
        found += len(have.intersection(map(back.__add__, map(far.__getitem__, sides))))
    return found // 4


def solve(s):
    return '\n'.join(str(count(pts)) for pts in groups(s))


def wrong_axis_aligned(s):
    # Only finds squares whose sides are parallel to the axes.
    out = []
    for pts in groups(s):
        have, rows = set(pts), {}
        for x, y in pts:
            rows.setdefault(y, []).append(x)
        found = 0
        for y, xs in rows.items():
            for a in xs:
                for b in xs:
                    found += a < b and (a, y + b - a) in have and (b, y + b - a) in have
        out.append(str(found))
    return '\n'.join(out)


def wrong_hash_collision(s):
    # Packs a point as x * 20001 + y, which collides once y is negative.
    out = []
    for pts in groups(s):
        code = [x * 20001 + y for x, y in pts]
        turn = [x - y * 20001 for x, y in pts]
        have, found = set(code), -len(pts)
        for x, y in pts:
            back = y * 20001 - x
            base = back + x * 20001 + y
            found += sum(1 for c, t in zip(code, turn) if t + base in have and c + t + back in have)
        out.append(str(found // 4))
    return '\n'.join(out)


def fmt(sets):
    return ''.join(f'{len(pts)}\n' + ''.join(f'{x} {y}\n' for x, y in pts) for pts in sets) + '0\n'


def cloud(r, n, lo, hi):
    pts = set()
    while len(pts) < n:
        pts.add((r.randint(lo, hi), r.randint(lo, hi)))
    pts = list(pts)
    r.shuffle(pts)
    return pts


def tilted(r, n, span):
    # Whole squares in random position, so that tilted ones are plentiful.
    pts = set()
    while len(pts) < n - 3:
        x, y, dx, dy = (r.randint(-span, span) for _ in range(4))
        pts.update(p for p in ((x, y), (x + dx, y + dy), (x + dx - dy, y + dy + dx), (x - dy, y + dx))
                   if max(map(abs, p)) <= 20000)
    pts = list(pts)[:n]
    r.shuffle(pts)
    return pts


def cases(r):
    block = [(x, y) for y in (0, 2, 1) for x in range(3)]
    out = [fmt([[(1, 0), (0, 1), (1, 1), (0, 0)], block, [(-2, 5), (3, 7), (0, 0), (5, 2)]])]
    out.append(fmt([[(0, 0)]]))
    out.append(fmt([[(0, 0), (1, 0), (1, 1)], [(0, 0), (2, 0), (2, 1), (0, 1)], [(0, 0), (1, 1), (2, 0), (1, -1)]]))
    out.append(fmt([[(0, 0), (1, 0), (1, 1), (1, 2), (0, 2), (1, -20000)], [(0, 0), (1, 1), (0, 1), (2, 2)]]))
    out.append(fmt([[(x + (y % 2), y - 20001 * (y % 2)) for x in range(-3, 4) for y in range(8)]]))
    out.append(fmt([[(-20000, -20000), (20000, -20000), (20000, 20000), (-20000, 20000), (0, 0)],
                    [(-20000, 0), (0, -20000), (20000, 0), (0, 20000), (0, 0)]]))
    out.append(fmt([[(x, y) for x in range(4) for y in range(4)], [(x, 0) for x in range(50)]]))
    out.append(fmt([cloud(r, n, 0, 3) for n in (5, 7, 9, 11, 13)]))
    out.append(fmt([cloud(r, n, -3, 3) for n in (10, 20, 30, 40)]))
    out.append(fmt([cloud(r, 200, -10, 10), cloud(r, 300, -20000, 20000), tilted(r, 100, 6)]))
    out.append(fmt([[(x - 20000, y - 20000) for x, y in cloud(r, 60, 0, 8)], [(20000 - x, y - 20000) for x, y in cloud(r, 60, 0, 8)]]))
    out.append(fmt([tilted(r, n, span) for n, span in ((50, 4), (200, 10), (500, 20), (1000, 30), (1000, 10000))]))
    out.append(fmt([[(x - 16, y - 16) for x in range(32) for y in range(32)][:1000], [(x, 0) for x in range(-500, 500)],
                    [(x, x) for x in range(-500, 500)]]))
    full = [[(x * 3 - 40, y * 7 - 100) for x in range(25) for y in range(40)], [(x, y) for x in range(-20, 20) for y in range(-12, 13)]]
    full += [cloud(r, 1000, lo, hi) for lo, hi in ((0, 31), (-20, 20), (-40, 40), (-20000, 20000), (19950, 20000), (-20000, -19960))]
    full += [tilted(r, 1000, span) for span in (9, 12, 25, 60, 300, 5000, 20000)]
    out.append(fmt(full))
    out.append(fmt([cloud(r, 1000, 0, 32 + k) for k in range(15)]))
    return out
