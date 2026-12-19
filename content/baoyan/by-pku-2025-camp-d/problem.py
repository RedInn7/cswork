LEVEL = '中等'
TAGS = ['动态规划', '最长上升子序列']
SAMPLES = 1
MAX_N = 1000


def heights(s):
    n, *h = map(int, s.split())
    return h[:n]


def runs(h, before):
    # best[i]: the longest run ending at i in which before(previous, next) holds.
    best = [1] * len(h)
    for i in range(len(h)):
        for j in range(i):
            if before(h[j], h[i]) and best[j] >= best[i]:
                best[i] = best[j] + 1
    return best


def route(h, lower, higher=None):
    up = runs(h, lower)
    down = runs(h[::-1], higher or lower)[::-1]
    return max(a + b - 1 for a, b in zip(up, down))


def solve(s):
    return str(route(heights(s), lambda a, b: a < b))


def wrong_allows_equal(s):
    # Lets the route stay at the same altitude.
    return str(route(heights(s), lambda a, b: a <= b))


def wrong_never_descends(s):
    # Only the uphill part: a plain longest increasing subsequence.
    return str(max(runs(heights(s), lambda a, b: a < b)))


def wrong_summit_counted_twice(s):
    # up[i] + down[i] without removing the summit shared by both.
    return str(route(heights(s), lambda a, b: a < b) + 1)


def fmt(h):
    return f'{len(h)}\n{" ".join(map(str, h))}\n'


def cases(r):
    out = [fmt([186, 186, 150, 200, 160, 130, 197, 220])]
    out += [fmt(h) for h in ([5, 5], [1, 2], [2, 1], [3, 3, 3, 3], [1, 3, 2, 4, 3, 5, 4], [5, 1, 5, 1, 5], [0, 1000, 0, 1000, 0])]
    for n, top in [(12, 6), (60, 20), (300, 1000), (1000, 5), (1000, 40), (1000, 1000)]:
        out.append(fmt([r.randint(0, top) for _ in range(n)]))
    out.append(fmt(list(range(1000))))
    out.append(fmt(list(range(1000, 0, -1))))
    out.append(fmt([k if k <= 500 else 1000 - k for k in range(1000)]))
    out.append(fmt([42] * 1000))
    # Plateaus on a hill: equal neighbours must be skipped.
    out.append(fmt([min(k, 999 - k) // 3 for k in range(1000)]))
    return out
