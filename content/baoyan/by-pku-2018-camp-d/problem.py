from collections import deque

LEVEL = '中等'
TAGS = ['广度优先搜索', '动态规划', '完全背包']
SAMPLES = 1
MAX_N = 100


def read(s):
    t = list(map(int, s.split()))
    return [t[k:k + 6] for k in range(1, 1 + 6 * t[0], 6)]


def fewest(coins, lo=-99, hi=199):
    # Shortest number of +coin / -coin steps from 0 to every amount, staying inside [lo, hi].
    dist = {0: 0}
    queue = deque([0])
    while queue:
        v = queue.popleft()
        for c in coins:
            for u in (v + c, v - c):
                if lo <= u <= hi and u not in dist:
                    dist[u] = dist[v] + 1
                    queue.append(u)
    return [dist[v] for v in range(1, 101)]


def line(counts):
    total = sum(counts)
    return f'{total // 100}.{total % 100:02d} {max(counts)}'


def solve(s):
    return '\n'.join(line(fewest(coins)) for coins in read(s))


def wrong_pay_only(s):
    # Never lets the cashier give change: a plain unbounded knapsack.
    out = []
    for coins in read(s):
        best = [0] + [10 ** 9] * 100
        for v in range(1, 101):
            best[v] = min(best[v - c] for c in coins if c <= v) + 1
        out.append(line(best[1:]))
    return '\n'.join(out)


def wrong_narrow_range(s):
    # Keeps every intermediate amount inside 0..100.
    return '\n'.join(line(fewest(coins, 0, 100)) for coins in read(s))


def wrong_one_change_coin(s):
    # Allows at most one coin of change after an ordinary knapsack payment.
    out = []
    for coins in read(s):
        best = [0] + [10 ** 9] * 200
        for v in range(1, 201):
            best[v] = min(best[v - c] for c in coins if c <= v) + 1
        out.append(line([min([best[v]] + [best[v + c] + 1 for c in coins]) for v in range(1, 101)]))
    return '\n'.join(out)


def fmt(sets):
    return f'{len(sets)}\n' + ''.join(' '.join(map(str, c)) + '\n' for c in sets)


def cases(r):
    def rand(top=99):
        return [1] + sorted(r.sample(range(2, top + 1), 5))

    out = [fmt([[1, 2, 5, 10, 20, 50], [1, 24, 34, 39, 46, 50], [1, 2, 3, 7, 19, 72]])]
    out.append(fmt([[1, 2, 3, 4, 5, 6]]))
    out.append(fmt([[1, 95, 96, 97, 98, 99]]))
    out.append(fmt([[1, 51, 52, 53, 54, 55], [1, 34, 67, 68, 69, 70], [1, 60, 70, 80, 90, 99]]))
    out.append(fmt([[1, 3, 9, 27, 81, 82], [1, 2, 4, 8, 16, 32], [1, 5, 10, 25, 50, 75], [1, 11, 22, 33, 44, 55]]))
    out.append(fmt([rand() for _ in range(10)]))
    out.append(fmt([rand(12) for _ in range(40)]))
    out.append(fmt([rand() for _ in range(100)]))
    out.append(fmt([[1] + sorted(r.sample(range(50, 100), 5)) for _ in range(100)]))
    out.append(fmt([[1] + sorted(r.sample(range(2, 100), 5)) for _ in range(100)]))
    return out
