LEVEL = '简单'
TAGS = ['字符串', '数学']
SAMPLES = 1
MAX_N = (1000, 10 ** 6)


def queries(s):
    out = []
    for tok in s.split():
        if tok == '0':
            break
        out.append(tok)
    return out


def size(s):
    q = queries(s)
    return len(q), max(map(int, q))


def best(n):
    nines = '9' * (len(n) - 1)
    return n if n.startswith(nines) else nines


def solve(s):
    return '\n'.join(best(n) for n in queries(s))


def wrong_always_nines(s):
    # Always answers with the shorter run of 9s unless n is a single digit, so 995 gives 99.
    return '\n'.join(n if len(n) == 1 else '9' * (len(n) - 1) for n in queries(s))


def wrong_all_nines_only(s):
    # Keeps n only when every digit is 9, forgetting numbers like 995 or 91.
    return '\n'.join(n if set(n) == {'9'} or len(n) == 1 else '9' * (len(n) - 1) for n in queries(s))


def wrong_numeric(s):
    # Compares as numbers instead of strings: the largest number is n itself.
    return '\n'.join(queries(s))


def fmt(ns):
    return '\n'.join(map(str, ns)) + '\n0\n'


def cases(r):
    out = [fmt([9, 19, 871])]
    out.append(fmt([1]))
    out.append(fmt([10 ** 6]))
    out.append(fmt(range(1, 121)))
    out.append(fmt([90, 91, 98, 99, 100, 989, 990, 995, 999, 1000, 9989, 9990, 9999, 99990, 99998, 999990, 999999]))
    out.append(fmt([r.randint(1, 10 ** 6) for _ in range(200)]))
    edge = [10 ** k - d for k in range(1, 7) for d in range(0, 12) if 10 ** k - d >= 1]
    out.append(fmt(edge + [10 ** k + d for k in range(1, 6) for d in range(0, 3)]))
    big = [r.randint(1, 10 ** 6) for _ in range(700)] + [r.randint(990000, 10 ** 6) for _ in range(299)] + [10 ** 6]
    r.shuffle(big)
    out.append(fmt(big))
    return out
