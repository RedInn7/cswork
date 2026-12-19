LEVEL = '简单'
TAGS = ['数学', '质因数分解']
SAMPLES = 1
MAX_N = 99


def factors(n):
    out, p = [], 2
    while p * p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if e:
            out.append((p, e))
        p += 1
    if n > 1:
        out.append((n, 1))
    return out


def solve(s):
    return '*'.join(f'{p}^{e}' if e > 1 else str(p) for p, e in factors(int(s)))


def wrong_drop_last(s):
    # Stops at the square root and forgets the prime that is left over.
    n, out, p = int(s), [], 2
    while p * p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if e:
            out.append(f'{p}^{e}' if e > 1 else str(p))
        p += 1
    return '*'.join(out)


def wrong_always_power(s):
    # Writes the exponent even when it is 1.
    return '*'.join(f'{p}^{e}' for p, e in factors(int(s)))


def wrong_repeat(s):
    # Repeats the prime instead of writing a power.
    return '*'.join('*'.join([str(p)] * e) for p, e in factors(int(s)))


def cases(r):
    fixed = [2, 3, 4, 8, 49, 64, 81, 96, 97, 98, 99]
    rest = r.sample([n for n in range(2, 100) if n != 60 and n not in fixed], 45)
    return ['60\n'] + [f'{n}\n' for n in fixed + sorted(rest)]
