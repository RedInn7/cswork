LEVEL = '简单'
TAGS = ['数组', '模拟']
SAMPLES = 4
MAX_N = 100


def levels(s):
    n, *h = map(int, s.split())
    return h[:n]


def solve(s):
    h = [-1] + levels(s) + [-1]
    return str(sum(h[i - 1] < h[i] > h[i + 1] for i in range(1, len(h) - 1)))


def wrong_inner_only(s):
    # Forgets that the two ends can be peaks.
    h = levels(s)
    return str(sum(h[i - 1] < h[i] > h[i + 1] for i in range(1, len(h) - 1)))


def wrong_not_strict(s):
    # Counts a station that only ties with a neighbour.
    h = [-1] + levels(s) + [-1]
    return str(sum(h[i - 1] <= h[i] >= h[i + 1] for i in range(1, len(h) - 1)))


def fmt(h):
    return f'{len(h)}\n{" ".join(map(str, h))}\n'


def cases(r):
    out = [fmt([8, 12, 7, 3, 6]), fmt([8, 2, 3, 1, 1, 2, 1]), fmt([1, 2, 3, 3, 2]), fmt([1, 2])]
    out += [fmt(h) for h in ([5, 5], [2, 1], [0, 0, 0], [1, 2, 3, 4, 5], [5, 4, 3, 2, 1], [3, 3, 1, 3, 3], [0, 10000, 0, 10000])]
    for n, top in [(10, 3), (30, 5), (100, 2), (100, 10), (100, 10000)]:
        out.append(fmt([r.randint(0, top) for _ in range(n)]))
    out.append(fmt([10000 * (k % 2) for k in range(100)]))
    out.append(fmt([7] * 100))
    return out
