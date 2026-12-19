LEVEL = '简单'
TAGS = ['数学', '素数', '枚举']
SAMPLES = 1
MAX_N = (100000, 100000)


def is_prime(x):
    if x < 2:
        return False
    d = 2
    while d * d <= x:
        if x % d == 0:
            return False
        d += 1
    return True


def answer(s, prime):
    m, n = map(int, s.split())
    found = [str(p) for p in range(m, n + 1) if prime(p) and prime(int(str(p)[::-1]))]
    return ','.join(found) or 'No'


def solve(s):
    return answer(s, is_prime)


def wrong_one_is_prime(s):
    # Treats 1 as a prime.
    return answer(s, lambda x: x == 1 or is_prime(x))


def wrong_square_slips(s):
    # Trial division stops one short, so squares of primes pass as primes.
    def prime(x):
        if x < 2:
            return False
        d = 2
        while d * d < x:
            if x % d == 0:
                return False
            d += 1
        return True

    return answer(s, prime)


def wrong_only_itself(s):
    # Lists every prime and never checks the reversal.
    m, n = map(int, s.split())
    return ','.join(str(p) for p in range(m, n + 1) if is_prime(p)) or 'No'


def cases(r):
    out = ['10 35', '1 1', '1 10', '2 2', '4 4', '8 10', '19 19', '20 30', '13 13', '1 100', '90 130',
           '9990 10010', '100000 100000', '99990 100000', '1 100000', '24 28']
    for top in (200, 3000, 100000):
        a, b = sorted(r.randint(1, top) for _ in range(2))
        out.append(f'{a} {b}')
    return out
