LEVEL = '中等'
TAGS = ['动态规划', '计数']
SAMPLES = 1
MAX_N = (49, 5)


def solve(s):
    n, m = map(int, s.split())
    # f[j]: arrangements of the pits so far whose last j pits are filled (j < m).
    f = [1] + [0] * (m - 1)
    for _ in range(n):
        f = [sum(f)] + f[:-1]
    return str(sum(f))


def wrong_allow_m(s):
    # Off by one: only m + 1 filled pits in a row are treated as an explosion.
    n, m = map(int, s.split())
    f = [1] + [0] * m
    for _ in range(n):
        f = [sum(f)] + f[:-1]
    return str(sum(f))


def wrong_boundary(s):
    # f[i] = 2 f[i-1] - f[i-m-1], but at i = m it forgets to remove the all-filled arrangement.
    n, m = map(int, s.split())
    f = [1]
    for i in range(1, n + 1):
        f.append(2 * f[-1] - (f[i - m - 1] if i > m else 0))
    return str(f[n])


def wrong_int32(s):
    # Stores the count in a 32-bit signed integer.
    v = int(solve(s)) & 0xFFFFFFFF
    return str(v - (1 << 32) if v >> 31 else v)


def cases(r):
    out = ['4 3', '2 2', '2 5', '3 2', '5 5', '6 5', '49 2', '49 5', '49 3', '49 4', '32 5', '31 2', '10 3']
    seen = set(out)
    while len(out) < 22:
        c = f'{r.randint(2, 49)} {r.randint(2, 5)}'
        if c not in seen:
            seen.add(c)
            out.append(c)
    return [c + '\n' for c in out]
