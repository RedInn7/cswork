LEVEL = '简单'
TAGS = ['动态规划', '计数']
SAMPLES = 1
MAX_N = (100, 50)


def queries(s):
    t = list(map(int, s.split()))
    out = []
    for i in range(0, len(t) - 1, 2):
        if t[i] == 0 and t[i + 1] == 0:
            break
        out.append((t[i], t[i + 1]))
    return out


def size(s):
    q = queries(s)
    return len(q), max(n for n, _ in q)


def count(n, k, ok, wrap=False):
    f = [1] + [0] * n
    for i in range(1, n + 1):
        f[i] = sum(f[i - st] for st in range(1, min(i, k) + 1) if ok(st))
        if wrap:
            f[i] = (f[i] + 2 ** 31) % 2 ** 32 - 2 ** 31
    return f[n]


def run(s, ok, wrap=False):
    return '\n'.join(str(count(n, k, ok, wrap)) for n, k in queries(s))


def solve(s):
    return run(s, lambda st: '4' not in str(st))


def wrong_last_digit(s):
    # Only rejects moves ending in 4, so 40 to 49 (except 44) slip through.
    return run(s, lambda st: st % 10 != 4)


def wrong_only_four(s):
    # Only rejects the move of exactly 4 steps.
    return run(s, lambda st: st != 4)


def wrong_int32(s):
    # Keeps the counts in 32-bit integers, which overflow for large n.
    return run(s, lambda st: '4' not in str(st), True)


def fmt(q):
    return ''.join(f'{n} {k}\n' for n, k in q) + '0 0\n'


def cases(r):
    out = [fmt([(10, 1), (10, 2), (18, 8)])]
    out.append(fmt([(1, 1)]))
    out.append(fmt([(50, 50)]))
    out.append(fmt([(n, k) for n in range(1, 9) for k in range(1, n + 1)]))
    out.append(fmt([(4, 4), (4, 3), (5, 4), (14, 14), (15, 14), (24, 24), (40, 40), (44, 44), (49, 49), (50, 39), (50, 40), (50, 49), (50, 1), (50, 2), (50, 3)]))
    out.append(fmt([(n, r.randint(1, n)) for n in (r.randint(1, 30) for _ in range(60))]))
    out.append(fmt([(n, k) for n in range(41, 51) for k in range(n - 9, n + 1)]))
    return out
