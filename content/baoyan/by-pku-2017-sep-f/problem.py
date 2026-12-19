from collections import deque

LEVEL = '中等'
TAGS = ['广度优先搜索', '素数']
SAMPLES = 1
MAX_N = 100

SIEVE = [True] * 10000
for _p in range(2, 100):
    if SIEVE[_p]:
        for _q in range(_p * _p, 10000, _p):
            SIEVE[_q] = False
PRIMES = [p for p in range(1000, 10000) if SIEVE[p]]


def steps(a, b, low=1000, ok=lambda v: SIEVE[v]):
    dist = {a: 0}
    queue = deque([a])
    while queue:
        v = queue.popleft()
        if v == b:
            return dist[v]
        for unit in (1, 10, 100, 1000):
            base = v - v // unit % 10 * unit
            for digit in range(10):
                w = base + digit * unit
                if w >= low and w not in dist and ok(w):
                    dist[w] = dist[v] + 1
                    queue.append(w)
    return None


def answer(s, **kw):
    v = list(map(int, s.split()))
    out = []
    for k in range(v[0]):
        d = steps(v[1 + 2 * k], v[2 + 2 * k], **kw)
        out.append('Impossible' if d is None else str(d))
    return '\n'.join(out)


def solve(s):
    return answer(s)


def wrong_leading_zero(s):
    # Lets the first digit become 0 on the way.
    return answer(s, low=2)


def wrong_digit_count(s):
    # Counts the digits that differ, ignoring that every step must be a prime.
    v = list(map(str, s.split()))
    return '\n'.join(str(sum(x != y for x, y in zip(v[1 + 2 * k], v[2 + 2 * k]))) for k in range(int(v[0])))


def wrong_small_factors(s):
    # Only rules out multiples of 2, 3, 5 and 7 instead of testing for primes.
    return answer(s, ok=lambda v: all(v % p for p in (2, 3, 5, 7)))


def fmt(pairs):
    return f'{len(pairs)}\n' + ''.join(f'{a} {b}\n' for a, b in pairs)


def cases(r):
    out = [fmt([(1033, 8179), (1373, 8017), (1033, 1033)])]
    out.append(fmt([(1009, 1009)]))
    out.append(fmt([(1009, 9973), (9973, 1009), (1013, 1019), (1019, 1013)]))
    out.append(fmt([(r.choice(PRIMES), r.choice(PRIMES)) for _ in range(10)]))
    out.append(fmt([(p, p) for p in r.sample(PRIMES, 20)]))
    # Pairs whose cheapest route would pass through a number with a leading zero.
    tricky = []
    while len(tricky) < 100:
        a, b = r.choice(PRIMES), r.choice(PRIMES)
        if steps(a, b) != steps(a, b, low=2):
            tricky.append((a, b))
    out.append(fmt(tricky[:30]))
    out.append(fmt(tricky))
    for _ in range(3):
        out.append(fmt([(r.choice(PRIMES), r.choice(PRIMES)) for _ in range(100)]))
    far = sorted(PRIMES, key=lambda p: -steps(1033, p))[:50]
    out.append(fmt([(1033, p) for p in far] + [(p, 1033) for p in far]))
    return out
