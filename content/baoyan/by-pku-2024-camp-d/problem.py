LEVEL = '中等'
TAGS = ['动态规划', '最长上升子序列']
SAMPLES = 1
MAX_N = (99, 99)


def groups(s):
    data = list(map(int, s.split()))
    out, pos = [], 1
    for _ in range(data[0]):
        n = data[pos]
        out.append(data[pos + 1:pos + 1 + n])
        pos += n + 1
    return out


def size(s):
    g = groups(s)
    return len(g), max(map(len, g))


def falling(h):
    # Longest strictly decreasing subsequence, read from left to right.
    best = [1] * len(h)
    for i in range(len(h)):
        for j in range(i):
            if h[j] > h[i] and best[j] + 1 > best[i]:
                best[i] = best[j] + 1
    return max(best)


def solve(s):
    return '\n'.join(str(max(falling(h), falling(h[::-1]))) for h in groups(s))


def wrong_rightward_only(s):
    # Only considers gliding to the right.
    return '\n'.join(str(falling(h)) for h in groups(s))


def wrong_nearest_lower(s):
    # From every start, always lands on the nearest lower tower instead of choosing which to skip.
    def greedy(h):
        best = 0
        for i in range(len(h)):
            cur, steps = h[i], 1
            for x in h[i + 1:]:
                if x < cur:
                    cur, steps = x, steps + 1
            best = max(best, steps)
        return best

    return '\n'.join(str(max(greedy(h), greedy(h[::-1]))) for h in groups(s))


def wrong_adjacent_only(s):
    # Believes towers cannot be skipped and counts the longest contiguous monotone run.
    def run(h):
        best = cur = 1
        for a, b in zip(h, h[1:]):
            cur = cur + 1 if a > b else 1
            best = max(best, cur)
        return best

    return '\n'.join(str(max(run(h), run(h[::-1]))) for h in groups(s))


def fmt(g):
    return f'{len(g)}\n' + ''.join(f'{len(h)}\n{" ".join(map(str, h))}\n' for h in g)


def cases(r):
    out = [fmt([[300, 207, 155, 299, 298, 170, 158, 65], [65, 158, 170, 298, 299, 155, 207, 300],
                [2, 1, 3, 4, 5, 6, 7, 8, 9, 10]])]
    out.append(fmt([[5]]))
    out.append(fmt([[1, 2], [2, 1], [3, 1, 2], [2, 3, 1], [1, 9999]]))
    out.append(fmt([[9, 2, 8, 3, 7, 4, 6, 5], [5, 1, 4, 2, 3], [10, 20, 30, 5, 25, 15]]))
    out.append(fmt([r.sample(range(1, 30), r.randint(1, 12)) for _ in range(40)]))
    out.append(fmt([r.sample(range(1, 10000), r.randint(1, 99)) for _ in range(99)]))
    big = [r.sample(range(1, 10000), 99) for _ in range(95)]
    big += [list(range(1, 100)), list(range(9999, 9900, -1))]
    # Mostly rising with a few dips, and its mirror image.
    wavy = sorted(r.sample(range(1, 10000), 99))
    for _ in range(12):
        i, j = r.sample(range(99), 2)
        wavy[i], wavy[j] = wavy[j], wavy[i]
    big += [wavy, wavy[::-1]]
    out.append(fmt(big))
    return out
