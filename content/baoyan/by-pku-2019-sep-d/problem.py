LEVEL = '中等'
TAGS = ['动态规划']
SAMPLES = 1
MAX_N = 1000


def read(s):
    n, *a = map(int, s.split())
    return a[:n]


def best_sums(a, fits):
    f = []
    for i, x in enumerate(a):
        f.append(x + max((f[j] for j in range(i) if fits(a[j], x)), default=0))
    return f


def solve(s):
    return str(max(best_sums(read(s), lambda u, v: u < v)))


def wrong_not_strict(s):
    # Lets equal numbers follow one another.
    return str(max(best_sums(read(s), lambda u, v: u <= v)))


def wrong_longest_first(s):
    # Takes the longest increasing subsequence (the heaviest among those) instead of the heaviest overall.
    a = read(s)
    f = []
    for i, x in enumerate(a):
        length, total = max(((f[j][0], f[j][1]) for j in range(i) if a[j] < x), default=(0, 0))
        f.append((length + 1, total + x))
    return str(max(f)[1])


def wrong_contiguous(s):
    # Only considers runs of adjacent elements.
    a = read(s)
    best = run = a[0]
    for u, v in zip(a, a[1:]):
        run = run + v if u < v else v
        best = max(best, run)
    return str(best)


def wrong_ends_at_last(s):
    # Reports the best subsequence ending at the last element.
    return str(best_sums(read(s), lambda u, v: u < v)[-1])


def fmt(a):
    return f'{len(a)}\n{" ".join(map(str, a))}\n'


def cases(r):
    out = [fmt([1, 7, 3, 5, 9, 4, 8])]
    out += [fmt(a) for a in ([100, 1, 2, 3], [0], [10000], [5, 5], [0, 0, 0], [3, 2, 1], [1, 2, 3], [0, 5], [5, 0],
                             [2, 2, 3, 3, 4, 4], [10, 1, 2, 3, 4], [1, 100, 2, 3, 4, 5], [4, 1, 5, 2, 6, 3, 7])]
    for n, top in [(8, 5), (12, 20), (40, 10), (200, 10000), (1000, 3), (1000, 50), (1000, 10000), (1000, 10000)]:
        out.append(fmt([r.randint(0, top) for _ in range(n)]))
    out.append(fmt([10000] * 1000))
    out.append(fmt(list(range(9001, 10001))))
    out.append(fmt(list(range(10000, 9000, -1))))
    out.append(fmt([9000 + k // 2 for k in range(1000)]))
    out.append(fmt(sorted(r.randint(0, 10000) for _ in range(999)) + [0]))
    return out
