LEVEL = '简单'
TAGS = ['数学', '素数筛']
SAMPLES = 1
MAX_N = 100000


def size(s):
    return max(map(int, s.split()))


def sieve(n, one=False):
    flag = [True] * (n + 1)
    flag[0] = False
    flag[1] = one
    for p in range(2, int(n ** 0.5) + 1):
        if flag[p]:
            flag[p * p::p] = [False] * len(flag[p * p::p])
    return flag


def solve(s):
    x, y = sorted(map(int, s.split()))
    return str(sum(sieve(y)[x:]))


def wrong_assumes_order(s):
    # Loops from X up to Y without swapping, so nothing is counted when X > Y.
    x, y = map(int, s.split())
    return str(sum(sieve(max(x, y))[x:y + 1]))


def wrong_one_is_prime(s):
    # Treats 1 as a prime.
    x, y = sorted(map(int, s.split()))
    return str(sum(sieve(y, True)[x:]))


def wrong_open_end(s):
    # Leaves the larger endpoint out of the range.
    x, y = sorted(map(int, s.split()))
    return str(sum(sieve(y)[x:y]))


def cases(r):
    out = ['1 100', '100 1', '1 1', '2 2', '1 2', '3 2', '97 97', '90 96', '4 4', '1 100000', '100000 1',
           '99991 100000', '100000 99991', '100000 100000', '50000 49999']
    for top in (30, 1000, 100000, 100000, 100000):
        out.append(f'{r.randint(1, top)} {r.randint(1, top)}')
    return out
