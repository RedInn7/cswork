LEVEL = '中等'
TAGS = ['动态规划', '高精度']
SAMPLES = 1
MAX_N = (15, 50)


def groups(s):
    t = s.split()
    return [(int(t[k]), t[k + 1]) for k in range(0, len(t), 2)]


def size(s):
    g = groups(s)
    return len(g), max(len(d) for _, d in g)


def best(m, digits):
    n = len(digits)
    f = [int(digits[:i]) if i else 0 for i in range(n + 1)]
    for k in range(1, m + 1):
        f = [min((f[j] + int(digits[j:i]) for j in range(k, i)), default=None) for i in range(n + 1)]
    return f[n]


def solve(s):
    return '\n'.join(str(best(m, d)) for m, d in groups(s))


def wrong_even_pieces(s):
    # Cuts the digits into pieces of nearly equal length, short pieces first, without searching.
    out = []
    for m, d in groups(s):
        base, extra = divmod(len(d), m + 1)
        lengths = [base] * (m + 1 - extra) + [base + 1] * extra
        total = pos = 0
        for length in lengths:
            total += int(d[pos:pos + length])
            pos += length
        out.append(str(total))
    return '\n'.join(out)


def wrong_overflow(s):
    # Keeps everything in a signed 64-bit integer.
    def wrap(x):
        return (x + 2 ** 63) % 2 ** 64 - 2 ** 63

    out = []
    for m, d in groups(s):
        n = len(d)
        f = [wrap(int(d[:i])) if i else 0 for i in range(n + 1)]
        for k in range(1, m + 1):
            f = [min((wrap(f[j] + wrap(int(d[j:i]))) for j in range(k, i)), default=None) for i in range(n + 1)]
        out.append(str(f[n]))
    return '\n'.join(out)


def wrong_first_set_only(s):
    # Handles a single data set and stops.
    m, d = groups(s)[0]
    return str(best(m, d))


def fmt(g):
    return ''.join(f'{m}\n{d}\n' for m, d in g)


def cases(r):
    def digits(n, pool='123456789'):
        return ''.join(r.choice(pool) for _ in range(n))

    out = [fmt([(2, '123456'), (1, '123456'), (4, '12345')])]
    out.append(fmt([(0, '7'), (0, '95'), (1, '95'), (1, '91111'), (1, '19999'), (2, '9911111'), (3, '1111'), (0, '123456789')]))
    out.append(fmt([(r.randint(0, n - 1), digits(n)) for n in [r.randint(2, 9) for _ in range(15)]]))
    out.append(fmt([(r.randint(1, 4), digits(r.randint(12, 18), '19')) for _ in range(15)]))
    out.append(fmt([(0, digits(50)), (1, digits(50)), (2, digits(50)), (49, digits(50)), (48, digits(50))]))
    out.append(fmt([(m, '9' * 50) for m in (0, 1, 3, 7, 24, 25, 49)]))
    out.append(fmt([(r.randint(1, 49), digits(50)) for _ in range(15)]))
    out.append(fmt([(m, digits(50, '129')) for m in range(3, 48, 3)]))
    return out
