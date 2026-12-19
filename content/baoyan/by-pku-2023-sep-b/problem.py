LEVEL = '简单'
TAGS = ['数学', '枚举']
SAMPLES = 1
MAX_N = 1000


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def solve(s):
    n, a, b = map(int, s.split())
    bp, bq = 0, 1
    for q in range(1, n + 1):
        p = (a * q - 1) // b  # largest p with p/q < a/b
        if p * bq > bp * q:
            bp, bq = p, q
    g = gcd(bp, bq)
    return f'{bp // g} {bq // g}'


def wrong_not_strict(s):
    # Takes floor(a*q/b), so a fraction equal to A/B is accepted.
    n, a, b = map(int, s.split())
    bp, bq = 0, 1
    for q in range(1, n + 1):
        p = a * q // b
        if p * bq > bp * q:
            bp, bq = p, q
    g = gcd(bp, bq)
    return f'{bp // g} {bq // g}'


def wrong_not_reduced(s):
    # Keeps the last denominator reaching the best value and never reduces it.
    n, a, b = map(int, s.split())
    bp, bq = 0, 1
    for q in range(1, n + 1):
        p = (a * q - 1) // b
        if p * bq >= bp * q:
            bp, bq = p, q
    return f'{bp} {bq}'


def wrong_skip_n(s):
    # Loops over denominators below N and misses N itself.
    n, a, b = map(int, s.split())
    bp, bq = 0, 1
    for q in range(1, n):
        p = (a * q - 1) // b
        if p * bq > bp * q:
            bp, bq = p, q
    g = gcd(bp, bq)
    return f'{bp // g} {bq // g}'


def cases(r):
    out = ['100 7 13', '3 1 2', '10 2 7', '1000 1 999', '1000 998 999', '1000 1 2', '1000 500 999',
           '4 2 3', '5 1 4', '1000 333 667', '12 5 11', '1000 618 997']
    for top in (10, 10, 30, 30, 100, 1000, 1000, 1000):
        n = r.randint(3, top)
        b = r.randint(2, n - 1)
        out.append(f'{n} {r.randint(1, b - 1)} {b}')
    for _ in range(3):
        b = r.randint(600, 999)
        out.append(f'1000 {r.randint(1, b - 1)} {b}')
    return [c + '\n' for c in out]
