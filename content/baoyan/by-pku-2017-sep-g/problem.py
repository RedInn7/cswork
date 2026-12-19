from collections import Counter

LEVEL = '中等'
TAGS = ['哈希表', '折半枚举']
SAMPLES = 1
MAX_N = 50


def size(s):
    return max(abs(int(v)) for v in s.split())


def count(a, xs):
    cubes = [x ** 3 for x in xs]
    left = Counter(a[0] * p + a[1] * q for p in cubes for q in cubes)
    right = Counter(a[2] * p + a[3] * q for p in cubes for q in cubes)
    total = 0
    for p in cubes:
        last = a[4] * p
        for v, c in left.items():
            total += c * right.get(-v - last, 0)
    return total


XS = [x for x in range(-50, 51) if x]


def solve(s):
    return str(count(list(map(int, s.split())), XS))


def wrong_with_zero(s):
    # Lets the unknowns be 0.
    return str(count(list(map(int, s.split())), range(-50, 51)))


def wrong_miss_fifty(s):
    # range(-50, 50) leaves out x = 50.
    return str(count(list(map(int, s.split())), [x for x in range(-50, 50) if x]))


def wrong_int32(s):
    # Keeps the count in a 32-bit integer.
    v = int(solve(s)) & 0xFFFFFFFF
    return str(v - (1 << 32) if v >= 1 << 31 else v)


def cases(r):
    out = ['37 29 41 43 47\n', '0 0 0 0 0\n', '1 1 1 1 1\n', '1 -1 0 0 0\n', '50 50 50 50 50\n',
           '-50 50 -50 50 0\n', '1 2 3 4 5\n', '0 0 0 0 7\n', '1 0 0 0 -1\n', '50 -49 48 -47 46\n']
    for top in (3, 10, 50, 50):
        out.append(' '.join(str(r.randint(-top, top)) for _ in range(5)) + '\n')
    return out
