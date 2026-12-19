from math import gcd

LEVEL = '中等'
TAGS = ['数学', '扩展欧几里得']
SAMPLES = 1
MAX_N = 1000


def read(s):
    t = list(map(int, s.split()))
    return [tuple(t[k:k + 4]) for k in range(0, len(t) - 4, 4)]


def size(s):
    return len(read(s))


def inverse(a, m):
    # Extended Euclid; a and m are coprime.
    x, y, u, v = 1, 0, a % m if m > 1 else 0, m
    while v:
        q = u // v
        x, y, u, v = y, x - q * y, v, u - q * v
    return x % m


def loops(a, b, c, k, minimal=True):
    m = 1 << k
    d = (b - a) % m
    if c == 0:
        return '0' if d == 0 else 'FOREVER'
    g = gcd(c, m)
    if d % g:
        return 'FOREVER'
    return str(d // g * inverse(c // g, m // g) % (m // g if minimal else m))


def solve(s):
    return '\n'.join(loops(*q) for q in read(s))


def wrong_not_minimal(s):
    # Reduces the answer modulo 2^k instead of 2^k / gcd, so it is not always the first hit.
    return '\n'.join(loops(*q, minimal=False) for q in read(s))


def wrong_no_wraparound(s):
    # Only accepts B reached by plain addition, forgetting the variable wraps around.
    def plain(a, b, c, k):
        if a == b:
            return '0'
        return str((b - a) // c) if c and b > a and (b - a) % c == 0 else 'FOREVER'
    return '\n'.join(plain(*q) for q in read(s))


def wrong_always_32_bits(s):
    # Uses a 32-bit unsigned variable whatever k is.
    return '\n'.join(loops(a, b, c, 32) for a, b, c, k in read(s))


def fmt(qs):
    return ''.join(f'{a} {b} {c} {k}\n' for a, b, c, k in qs) + '0 0 0 0\n'


def rand(r, k, shift=0):
    # shift forces C to be a multiple of 2^shift, and B - A too in half of the instances.
    m = 1 << k
    a, b = r.randrange(m), r.randrange(m)
    c = (r.randrange(m) >> shift) << shift
    if shift and r.random() < 0.5:
        b = (a + ((r.randrange(m) >> shift) << shift)) % m
    return a, b, c, k


def cases(r):
    top = (1 << 32) - 1
    out = [fmt([(3, 3, 2, 16), (3, 7, 2, 16), (7, 3, 2, 16), (3, 4, 2, 16)])]
    out.append(fmt([(0, 1, 1, 1)]))
    out.append(fmt([(a, b, c, 1) for a in (0, 1) for b in (0, 1) for c in (0, 1) if (a, b, c) != (0, 0, 0)] + [(0, 0, 0, 1), (0, 0, 0, 32)]))
    out.append(fmt([(5, 5, 0, 8), (5, 6, 0, 8), (0, 4, 2, 3), (0, 4, 6, 3), (4, 0, 4, 3), (0, 6, 4, 3), (1, 0, 1, 32), (0, top, 1, 32),
                    (0, 1, top, 32), (top, 0, top, 32), (0, 1 << 31, 2, 32), (0, 1 << 31, 1 << 31, 32), (1, 0, 1 << 31, 32), (0, 3, 3, 2)]))
    out.append(fmt([(a, b, c, 3) for a in range(8) for b in range(8) for c in range(8) if a % 3 != 1 or c % 2][:1000]))
    out.append(fmt([rand(r, r.randint(1, 6)) for _ in range(300)]))
    out.append(fmt([rand(r, r.randint(7, 20), r.randint(0, 5)) for _ in range(600)]))
    out.append(fmt([rand(r, 32, r.choice([0, 0, 1, 2, 5, 12, 31])) for _ in range(1000)]))
    out.append(fmt([rand(r, r.randint(25, 32), r.randint(0, 3)) for _ in range(1000)]))
    return out
