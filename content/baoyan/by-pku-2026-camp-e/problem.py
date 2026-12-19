LEVEL = '中等'
TAGS = ['动态规划', '最长上升子序列']
SAMPLES = 1
MAX_N = 1000


def sizes(s):
    n, *a = map(int, s.split())
    return a[:n]


def ending(a, ok):
    f = [1] * len(a)
    for i in range(len(a)):
        for j in range(i):
            if ok(a[j], a[i]) and f[j] >= f[i]:
                f[i] = f[j] + 1
    return f


def best(a, ok):
    f = ending(a, ok)
    # Reversed with the comparison flipped: the longest piece starting at each task.
    g = ending(a[::-1], lambda x, y: ok(y, x))[::-1]
    ans = top = 0
    for i in range(len(a)):
        ans = max(ans, top + g[i])
        top = max(top, f[i])
    return ans


def solve(s):
    return str(best(sizes(s), lambda x, y: x >= y))


def wrong_strict(s):
    # Requires each task to be strictly smaller than the previous one.
    return str(best(sizes(s), lambda x, y: x > y))


def wrong_no_restart(s):
    # Never uses the restart.
    return str(max(ending(sizes(s), lambda x, y: x >= y)))


def wrong_first_line(s):
    # Reads the sizes from the second line only.
    lines = s.split('\n')
    a = list(map(int, lines[1].split()))
    return str(best(a, lambda x, y: x >= y))


def fmt(a, r=None):
    rows, i = [], 0
    while i < len(a):
        k = len(a) if r is None else r.randint(1, 12)
        rows.append(' '.join(map(str, a[i:i + k])))
        i += k
    return f'{len(a)}\n' + '\n'.join(rows) + '\n'


def cases(r):
    out = ['10\n1 5 4 3 2 10\n9 8 7 6\n']
    out += [fmt(a) for a in ([1, 1], [1, 2], [2, 1], [1, 2, 3], [5, 5, 5, 5], [3, 2, 1, 3, 2, 1, 3, 2, 1],
                             [1, 2, 3, 4, 5, 6], [4, 4, 1, 9, 9, 2], [1000000, 1, 1000000, 1], [2, 1, 4, 3, 6, 5, 8, 7])]
    for n, top in [(8, 4), (15, 6), (40, 10), (100, 5), (200, 1000), (500, 30), (1000, 3), (1000, 50), (1000, 1000000)]:
        out.append(fmt([r.randint(1, top) for _ in range(n)], r))
    out.append(fmt(list(range(1, 1001)), r))
    out.append(fmt(list(range(1000, 0, -1)), r))
    out.append(fmt([7] * 1000, r))
    # Three falling runs: one restart can join only two of them.
    out.append(fmt([v for base in (300, 700, 500) for v in range(base + 333, base, -1)] + [1], r))
    out.append(fmt([r.choice([k, 1000 - k]) * 1000 for k in range(1000)], r))
    return out
