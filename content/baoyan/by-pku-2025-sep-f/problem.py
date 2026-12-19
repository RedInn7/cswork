import heapq

LEVEL = '中等'
TAGS = ['贪心', '堆', '哈夫曼树']
SAMPLES = 1
MAX_N = 10000


def read(s):
    t = list(map(int, s.split()))
    return t[1:1 + t[0]]


def solve(s):
    h = read(s)
    heapq.heapify(h)
    total = 0
    while len(h) > 1:
        x = heapq.heappop(h) + heapq.heappop(h)
        total += x
        heapq.heappush(h, x)
    return str(total)


def wrong_sort_once(s):
    # Sorts once and keeps adding the next part to the growing piece, never re-picking the two smallest.
    h = sorted(read(s))
    total, cur = 0, h[0]
    for x in h[1:]:
        cur += x
        total += cur
    return str(total)


def wrong_int_overflow(s):
    # Keeps the total in a 32-bit signed integer.
    v = int(solve(s)) & 0xFFFFFFFF
    return str(v - (1 << 32) if v >= 1 << 31 else v)


def wrong_single_part(s):
    # With one part there is nothing to join, but this prints its complexity instead of 0.
    h = read(s)
    return str(h[0]) if len(h) == 1 else solve(s)


def fmt(h):
    return f'{len(h)}\n{" ".join(map(str, h))}\n'


def cases(r):
    seq = lambda n, top: [r.randint(1, top) for _ in range(n)]
    out = [fmt([1, 2, 9])]
    out += [fmt(h) for h in ([7], [10 ** 6], [4, 6], [3, 3, 3, 3], [1, 1, 1, 1, 1], [5, 4, 3, 2, 1], [2, 2, 3, 3, 4, 4])]
    for n, top in [(6, 5), (10, 10), (50, 100), (1000, 1000), (3000, 10 ** 6)]:
        out.append(fmt(seq(n, top)))
    out.append(fmt([1] * 10000))
    out.append(fmt([10 ** 6] * 10000))
    out.append(fmt(seq(10000, 10 ** 6)))
    out.append(fmt(seq(10000, 3)))
    out.append(fmt(list(range(10000, 0, -1))))
    return out
