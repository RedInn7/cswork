LEVEL = '中等'
TAGS = ['数学', '素数', '枚举']
SAMPLES = 1
MAX_N = 9


def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    # Bases 2, 3, 5, 7 decide every n below 3215031751.
    for a in (2, 3, 5, 7):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def palindromes(n):
    half = (n + 1) // 2
    for left in range(10 ** (half - 1), 10 ** half):
        t = str(left)
        yield int(t + t[::-1][n % 2:])


def show(found):
    return f'{len(found)}\n{" ".join(map(str, found))}'


def solve(s):
    return show([v for v in palindromes(int(s)) if is_prime(v)])


def wrong_even_none(s):
    # Believes no palindrome of even length is prime, forgetting 11.
    n = int(s)
    return show([] if n % 2 == 0 else [v for v in palindromes(n) if is_prime(v)])


def wrong_square(s):
    # Trial division stops one short of the square root, so squares of primes pass.
    def prime(v):
        if v < 2:
            return False
        d = 2
        while d * d < v:
            if v % d == 0:
                return False
            d += 1
        return True

    n = int(s)
    if n > 5:
        return solve(s)
    return show([v for v in palindromes(n) if prime(v)])


def cases(r):
    return [f'{n}\n' for n in range(1, 10)]
