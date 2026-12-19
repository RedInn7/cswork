from bisect import bisect_left

LEVEL = '中等'
TAGS = ['动态规划', '双指针']
SAMPLES = 1
MAX_N = 10000


def size(s):
    return int(s.split()[6])


def parse(s):
    v = list(map(int, s.split()))
    lim, cost, n, a, b = v[0:3], v[3:6], v[6], v[7], v[8]
    return lim, cost, min(a, b), max(a, b), [0, 0] + v[9:9 + n - 1]


def solve(s):
    lim, cost, a, b, d = parse(s)
    best = [0] * (b + 1)
    back = [a, a, a]
    for i in range(a + 1, b + 1):
        best[i] = 1 << 62
        for k in range(3):
            while d[i] - d[back[k]] > lim[k]:
                back[k] += 1
            if back[k] < i:
                best[i] = min(best[i], best[back[k]] + cost[k])
    return str(best[b])


def wrong_no_swap(s):
    # Assumes the first station number is the smaller one.
    v = list(map(int, s.split()))
    lim, cost, n, a, b = v[0:3], v[3:6], v[6], v[7], v[8]
    d = [0, 0] + v[9:9 + n - 1]
    best = {a: 0}
    for i in range(a + 1, b + 1):
        best[i] = min(best[j] + cost[k] for k in range(3) for j in range(a, i) if d[i] - d[j] <= lim[k])
    return str(best.get(b, 0))


def wrong_greedy(s):
    # Always rides as far as one ticket allows and pays for that distance.
    lim, cost, a, b, d = parse(s)
    total, i = 0, a
    while i < b:
        j = min(b, bisect_left(d, d[i] + lim[2] + 1, 1) - 1)
        total += next(cost[k] for k in range(3) if d[j] - d[i] <= lim[k])
        i = j
    return str(total)


def wrong_strict(s):
    # Treats a distance of exactly L as too far for that ticket.
    lim, cost, a, b, d = parse(s)
    best = [0] * (b + 1)
    for i in range(a + 1, b + 1):
        best[i] = 1 << 62
        for j in range(i - 1, a - 1, -1):
            if d[i] - d[j] > lim[2]:
                break
            best[i] = min(best[i], best[j] + next((cost[k] for k in range(3) if d[i] - d[j] < lim[k]), cost[2]))
    return str(best[b])


def fmt(lim, cost, a, b, d):
    return f'{" ".join(map(str, lim + cost))}\n{len(d) + 1}\n{a} {b}\n' + ''.join(f'{x}\n' for x in d)


def cases(r):
    def line(n, gap, lim3):
        d, x = [], 0
        for _ in range(n - 1):
            x += r.randint(1, min(gap, lim3))
            d.append(x)
        return d

    def make(n, gap, lim, cost, ends=None):
        d = line(n, gap, lim[2])
        a, b = ends or r.sample(range(1, n + 1), 2)
        text = fmt(lim, cost, a, b, d)
        assert int(solve(text)) <= 10 ** 9
        return text

    out = [fmt([3, 6, 8], [20, 30, 40], 2, 6, [3, 7, 8, 13, 15, 23])]
    out.append(fmt([3, 6, 8], [20, 30, 40], 6, 2, [3, 7, 8, 13, 15, 23]))
    out.append(fmt([1, 2, 3], [1, 2, 3], 1, 2, [3]))
    out.append(fmt([1, 2, 3], [1, 2, 3], 2, 1, [1]))
    out.append(fmt([2, 4, 6], [5, 6, 20], 1, 4, [2, 4, 6]))
    out.append(fmt([2, 4, 6], [5, 9, 10], 1, 5, [2, 4, 6, 8]))
    out.append(fmt([3, 5, 10], [10, 11, 12], 1, 6, [3, 6, 9, 10, 20]))
    out.append(fmt([1, 5, 9], [4, 5, 100], 7, 1, [1, 2, 3, 4, 5, 9]))
    for _ in range(6):
        lim = sorted(r.sample(range(1, 15), 3))
        cost = sorted(r.sample(range(1, 30), 3))
        n = r.randint(3, 12)
        out.append(make(n, 5, lim, cost))
    for _ in range(3):
        lim = sorted(r.sample(range(1, 200), 3))
        cost = sorted(r.sample(range(1, 1000), 3))
        out.append(make(r.randint(100, 400), 40, lim, cost))
    out.append(make(10000, 3, [5, 9, 14], [3, 5, 6], (1, 10000)))
    out.append(make(10000, 100000, [70000, 150000, 250000], [40000, 70000, 99000], (10000, 1)))
    out.append(make(10000, 100000, [10 ** 9 - 2, 10 ** 9 - 1, 10 ** 9], [10 ** 9 - 2, 10 ** 9 - 1, 10 ** 9], (2, 9999)))
    out.append(make(10000, 1, [1, 2, 3], [33000, 66000, 99999], (1, 10000)))
    return out
