import heapq

LEVEL = '困难'
TAGS = ['动态规划', '贪心', '堆']
SAMPLES = 1
MAX_N = (4000, 2000)
LOW = -10 ** 12


def read(s):
    t = list(map(int, s.split()))
    return t[1], t[2:2 + t[0]]


def regret(m, c, stop_at_loss=False):
    n = len(c)
    val = [LOW] + c + [LOW]
    left, right = list(range(-1, n + 1)), list(range(1, n + 3))
    gone = [False] * (n + 2)
    heap = [(-val[i], i) for i in range(1, n + 1)]
    heapq.heapify(heap)
    total = 0
    for _ in range(m):
        while gone[heap[0][1]]:
            heapq.heappop(heap)
        gain, i = heapq.heappop(heap)
        if stop_at_loss and gain >= 0:
            break
        total -= gain
        a, b = left[i], right[i]
        val[i] = max(LOW, val[a] + val[b] - val[i])
        gone[a] = gone[b] = True
        if a > 0:
            left[i] = left[a]
            right[left[a]] = i
        if b <= n:
            right[i] = right[b]
            left[right[b]] = i
        heapq.heappush(heap, (-val[i], i))
    return total


def solve(s):
    m, c = read(s)
    return str(regret(m, c))


def wrong_at_most_m(s):
    # Seats at most m viewers: stops as soon as one more viewer would lower the total.
    m, c = read(s)
    return str(regret(m, c, True))


def wrong_plain_greedy(s):
    # Takes the most comfortable free seat each time and never undoes a choice.
    m, c = read(s)
    taken, total = set(), 0
    for i in sorted(range(len(c)), key=lambda i: -c[i]):
        if len(taken) < m and i - 1 not in taken and i + 1 not in taken:
            taken.add(i)
            total += c[i]
    return str(total)


def wrong_parity(s):
    # Believes the seats must alternate from one end: tries only "start at seat 1" and "start at seat 2".
    m, c = read(s)
    return str(max(sum(c[k:k + 2 * m:2]) for k in (0, 1) if k + 2 * m - 2 < len(c)))


def fmt(m, c):
    return f'{len(c)} {m}\n{" ".join(map(str, c))}\n'


def cases(r):
    out = [fmt(3, [1, 5, 3, 4, 2])]
    out += [fmt(1, [7]), fmt(1, [3, 9]), fmt(2, [1, 5, 1]), fmt(2, [3, 4, 3]), fmt(1, [1, 5, 1]), fmt(2, [5, 1, 1, 5]), fmt(2, [1, 9, 1, 1]),
            fmt(2, [4, 9, 8, 9, 4, 1]), fmt(3, [4, 9, 8, 9, 4, 1]), fmt(3, [9, 1, 1, 9, 1, 9]), fmt(2, [10000, 10000, 10000]),
            fmt(4, [2, 7, 2, 7, 2, 7, 2]), fmt(3, [6, 1, 1, 6, 1, 1, 6])]
    for n, m, top in [(8, 3, 9), (9, 5, 9), (10, 5, 20), (12, 4, 5), (15, 8, 30), (30, 15, 100), (30, 11, 3), (101, 51, 10000),
                      (500, 200, 10000), (1000, 500, 50), (3999, 2000, 10000), (4000, 1, 10000), (4000, 1000, 10000), (4000, 1990, 10)]:
        out.append(fmt(m, [r.randint(1, top) for _ in range(n)]))
    out.append(fmt(2000, [r.randint(1, 10000) for _ in range(4000)]))
    out.append(fmt(2000, [10000] * 4000))
    out.append(fmt(1500, [10000 - (k % 2) * r.randint(0, 3) for k in range(4000)]))
    return out
