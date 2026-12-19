import math

LEVEL = '中等'
TAGS = ['图论', '最短路']
SAMPLES = 1
MAX_N = 200


def read(s):
    t = list(map(int, s.split()))
    lines, cur = [], []
    for k in range(4, len(t), 2):
        if t[k] == -1:
            lines.append(cur)
            cur = []
        else:
            cur.append((t[k], t[k + 1]))
    return (t[0], t[1]), (t[2], t[3]), lines


def size(s):
    return sum(map(len, read(s)[2]))


def minutes(s, rails='adjacent'):
    # Edge weights are metres at subway speed: a walked metre counts as 4.
    home, school, lines = read(s)
    pts = [home, school]
    rail = {}
    for line in lines:
        base = len(pts)
        pts += line
        for a in range(len(line)):
            for b in range(a + 1, len(line)):
                if b == a + 1 or rails == 'any':
                    rail[base + a, base + b] = rail[base + b, base + a] = math.dist(line[a], line[b])
        if rails == 'chained' and base > 2:
            rail[base - 1, base] = rail[base, base - 1] = math.dist(pts[base - 1], pts[base])
    n = len(pts)
    best = [math.inf] * n
    best[0] = 0
    done = [False] * n
    for _ in range(n):
        v = min((k for k in range(n) if not done[k]), key=best.__getitem__)
        done[v] = True
        for k in range(n):
            if not done[k]:
                d = best[v] + min(4 * math.dist(pts[v], pts[k]), rail.get((v, k), math.inf))
                if d < best[k]:
                    best[k] = d
    return best[1] * 60 / 40000


def solve(s):
    return str(int(minutes(s) + 0.5))


def wrong_any_two_stops(s):
    # Lets the train run straight between any two stops of a line, not just neighbours.
    return str(int(minutes(s, 'any') + 0.5))


def wrong_chained_lines(s):
    # Ignores the -1 -1 break and joins the last stop of a line to the first of the next.
    return str(int(minutes(s, 'chained') + 0.5))


def wrong_truncates(s):
    # Drops the fraction instead of rounding.
    return str(int(minutes(s)))


def wrong_walks_only(s):
    # Walks all the way or rides a single stretch between two neighbouring stops.
    home, school, lines = read(s)
    best = 4 * math.dist(home, school)
    for line in lines:
        for a in range(len(line) - 1):
            for u, v in ((line[a], line[a + 1]), (line[a + 1], line[a])):
                best = min(best, 4 * math.dist(home, u) + math.dist(u, v) + 4 * math.dist(v, school))
    return str(int(best * 60 / 40000 + 0.5))


def fmt(home, school, lines):
    return f'{home[0]} {home[1]} {school[0]} {school[1]}\n' + ''.join(
        ' '.join(f'{x} {y}' for x, y in line) + ' -1 -1\n' for line in lines)


def clear(text):
    # The rounded answer must not hinge on floating-point noise in any of the solutions here.
    return all(abs(minutes(text, mode) % 1 - 0.5) > 1e-3 for mode in ('adjacent', 'any', 'chained'))


def city(r, side, counts, step):
    def point():
        return r.randint(0, side), r.randint(0, side)
    lines = []
    for count in counts:
        x, y = point()
        line = [(x, y)]
        while len(line) < count:
            x = min(side, max(0, x + r.randint(-step, step)))
            y = min(side, max(0, y + r.randint(-step, step)))
            line.append((x, y))
        lines.append(line)
    return fmt(point(), point(), lines)


def cases(r):
    out = [fmt((0, 0), (10000, 1000), [[(0, 200), (5000, 200), (7000, 200)], [(2000, 600), (5000, 600), (10000, 600)]])]
    out.append(fmt((0, 0), (0, 0), [[(1, 1), (2, 2)]]))
    out.append(fmt((0, 0), (300, 400), [[(90000, 90000), (100000, 100000)]]))
    out.append(fmt((0, 0), (100000, 100000), [[(0, 0), (100000, 100000)]]))
    out.append(fmt((100000, 0), (0, 100000), [[(0, 0), (100000, 0)], [(0, 0), (0, 100000)]]))
    # A hairpin: the two ends are close, but the track goes far out and back.
    out.append(fmt((0, 0), (0, 3200), [[(0, 0), (60000, 1500), (0, 3200)]]))
    out.append(fmt((0, 1000), (50000, 1000), [[(0, 0), (20000, 30000), (50000, 0)], [(100, 1000), (120, 1000)]]))
    # Two separate lines whose facing ends are far apart.
    out.append(fmt((0, 0), (90000, 100), [[(0, 100), (30000, 100)], [(60000, 100), (90000, 0)]]))
    out.append(fmt((500, 500), (80000, 70000), [[(0, 0), (40000, 0)], [(40000, 0), (40000, 40000)], [(40000, 40000), (80000, 40000), (80000, 69000)]]))
    for side, counts, step in [(50, [2, 3], 20), (3000, [4, 4, 3], 900), (100000, [10] * 20, 15000), (100000, [200], 9000),
                               (100000, [2] * 100, 30000), (100000, [50, 50, 50, 50], 4000), (20000, [3] * 60 + [20], 6000)]:
        text = city(r, side, counts, step)
        while not clear(text):
            text = city(r, side, counts, step)
        out.append(text)
    assert all(map(clear, out))
    return out
