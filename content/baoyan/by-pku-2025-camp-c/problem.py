LEVEL = '中等'
TAGS = ['广度优先搜索', '贪心', '位运算']
SAMPLES = 1
MAX_N = (19, 999999)


def queries(s):
    n, *v = map(int, s.split())
    return [(v[2 * k], v[2 * k + 1]) for k in range(n)]


def size(s):
    q = queries(s)
    return len(q), max(max(p) for p in q)


def descents(x, round_up=True):
    # Every (value, cost) worth stopping at while x is halved again and again.
    # After k halvings only the two values around x / 2^k matter.
    level, out = {x: 0}, [(x, 0)]
    while max(level) > 1:
        nxt = {}
        for v, c in level.items():
            evens = [(v, c)] if v % 2 == 0 else [(v - 1, c + 1)] + ([(v + 1, c + 1)] if round_up else [])
            for e, cost in evens:
                if e and nxt.get(e // 2, cost + 2) > cost + 1:
                    nxt[e // 2] = cost + 1
        level = nxt
        out += level.items()
    return out


def dist(s, t, round_up=True):
    # Halvings never follow doublings on a shortest route, so both ends descend to a meeting point.
    down = descents(t, round_up)
    return min(c + d + abs(a - b) for a, c in descents(s, round_up) for b, d in down)


def solve(s):
    return '\n'.join(str(2 * dist(a, b)) for a, b in queries(s))


def wrong_one_way(s):
    # Forgets the trip back.
    return '\n'.join(str(dist(a, b)) for a, b in queries(s))


def wrong_always_round_down(s):
    # Before halving an odd moment it only ever steps down, never up.
    return '\n'.join(str(2 * dist(a, b, False)) for a, b in queries(s))


def wrong_only_larger_descends(s):
    # Shrinks the larger moment towards the smaller one; the smaller one never halves.
    return '\n'.join(str(2 * min(c + abs(v - min(a, b)) for v, c in descents(max(a, b)))) for a, b in queries(s))


def fmt(q):
    return f'{len(q)}\n' + ''.join(f'{a} {b}\n' for a, b in q)


def cases(r):
    top = 999999
    out = [fmt([(5, 17), (4, 8)])]
    out.append(fmt([(1, 2)]))
    out.append(fmt([(2, 1), (1, 3), (3, 1), (2, 3), (1, 4)]))
    out.append(fmt([(15, 31), (17, 63), (7, 1), (31, 1), (127, 3), (255, 1023)]))
    out.append(fmt([(1, top), (top, 1), (top, top - 1), (524288, 1), (524287, 524289), (1, 524287)]))
    out.append(fmt([(24, 40), (48, 80), (96, 160), (6, 10), (12, 20), (100, 36), (1000, 360)]))
    out.append(fmt([(r.randint(1, 60), r.randint(61, 120)) for _ in range(19)]))
    out.append(fmt([(r.randint(500, 3000), r.randint(1, 499)) for _ in range(19)]))
    out.append(fmt([(2 ** r.randint(1, 19) + r.randint(-1, 1), 2 ** r.randint(1, 19) - 2) for _ in range(19)]))
    for _ in range(3):
        out.append(fmt([(r.randint(1, top - 1), r.randint(1, top - 1) + 1) for _ in range(18)] + [(top, r.randint(1, 1000))]))
    # Long runs of 1 bits: stepping up before halving pays off.
    out.append(fmt([(r.choice([349525, 699051, 1048575 >> r.randint(0, 6)]), r.randint(1, top)) for _ in range(19)]))
    out.append(fmt([(top - k, top - 2 * k - 1) for k in range(19)]))
    return out
