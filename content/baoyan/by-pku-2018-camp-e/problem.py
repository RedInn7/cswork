from bisect import bisect_right

LEVEL = '中等'
TAGS = ['归并排序', '树状数组', '逆序对']
SAMPLES = 1
MAX_N = (100000, 10000000)


def read(s):
    t = list(map(int, s.split()))
    return t[1:1 + t[0]]


def size(s):
    a = read(s)
    return len(a), max(a)


def count(a, beats=lambda left, y: len(left) - bisect_right(left, 2 * y)):
    # Bottom-up merge sort; before two sorted runs merge, count the pairs across them.
    runs, total = [[x] for x in a], 0
    while len(runs) > 1:
        merged = []
        for k in range(0, len(runs) - 1, 2):
            left, right = runs[k], runs[k + 1]
            for y in right:
                total += beats(left, y)
            merged.append(sorted(left + right))
        if len(runs) % 2:
            merged.append(runs[-1])
        runs = merged
    return total


def solve(s):
    return str(count(read(s)))


def wrong_not_strict(s):
    # Counts ai >= 2*aj, so equal cases such as 0 and 0 slip in.
    from bisect import bisect_left
    return str(count(read(s), lambda left, y: len(left) - bisect_left(left, 2 * y)))


def wrong_plain_inversions(s):
    # Counts ordinary inversions ai > aj.
    return str(count(read(s), lambda left, y: len(left) - bisect_right(left, y)))


def wrong_int32(s):
    # Keeps the count in a 32-bit signed integer.
    v = count(read(s)) & 0xFFFFFFFF
    return str(v - (1 << 32) if v >= 1 << 31 else v)


def fmt(a):
    return f'{len(a)}\n{" ".join(map(str, a))}\n'


def cases(r):
    top = 10000000
    out = [fmt([0, 9, 8, 7, 6, 5, 4, 3, 2, 1])]
    out += [fmt(a) for a in ([0], [5], [0, 0], [1, 0], [2, 1], [3, 1], [4, 2, 1], [1, 2, 3, 4], [10, 5, 5, 2, 2, 1, 0, 0])]
    for n, hi in [(8, 6), (30, 10), (200, 50), (1000, 1000), (1000, top)]:
        out.append(fmt([r.randint(0, hi) for _ in range(n)]))
    out.append(fmt([r.randint(0, 3) for _ in range(100000)]))
    out.append(fmt([r.randint(0, 100000) for _ in range(100000)]))
    out.append(fmt([top] * 50000 + [r.randint(0, 4999999) for _ in range(50000)]))
    out.append(fmt(sorted(r.randint(0, top) for _ in range(100000))))
    out.append(fmt([r.randint(0, top) for _ in range(60000)]))
    return out
