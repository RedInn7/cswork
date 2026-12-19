LEVEL = '简单'
TAGS = ['动态规划', '最长上升子序列']
SAMPLES = 1
MAX_N = (99, 99)


def read(s):
    t = list(map(int, s.split()))
    sets, k = [], 1
    for _ in range(t[0]):
        sets.append(t[k + 1:k + 1 + t[k]])
        k += 1 + t[k]
    return sets


def size(s):
    sets = read(s)
    return len(sets), max(map(len, sets))


def rising(h):
    f = [1] * len(h)
    for i in range(len(h)):
        for j in range(i):
            if h[j] < h[i] and f[j] + 1 > f[i]:
                f[i] = f[j] + 1
    return max(f)


def solve(s):
    return '\n'.join(str(max(rising(h), rising(h[::-1]))) for h in read(s))


def wrong_one_direction(s):
    # Only considers gliding to the right.
    return '\n'.join(str(rising(h[::-1])) for h in read(s))


def wrong_adjacent_only(s):
    # Believes he must land on the very next building, so only contiguous runs count.
    def run(h):
        best = cur = 1
        for a, b in zip(h, h[1:]):
            cur = cur + 1 if a > b else 1
            best = max(best, cur)
        return best
    return '\n'.join(str(max(run(h), run(h[::-1]))) for h in read(s))


def wrong_nearest_lower(s):
    # Greedily jumps to the nearest lower building from every start.
    def greedy(h):
        best = 0
        for i in range(len(h)):
            cur, steps = h[i], 1
            for x in h[i + 1:]:
                if x < cur:
                    cur, steps = x, steps + 1
            best = max(best, steps)
        return best
    return '\n'.join(str(max(greedy(h), greedy(h[::-1]))) for h in read(s))


def fmt(sets):
    return f'{len(sets)}\n' + ''.join(f'{len(h)}\n{" ".join(map(str, h))}\n' for h in sets)


def cases(r):
    out = [fmt([[300, 207, 155, 299, 298, 170, 158, 65], [65, 158, 170, 298, 299, 155, 207, 300], [2, 1, 3, 4, 5, 6, 7, 8, 9, 10]])]
    out.append(fmt([[7]]))
    out.append(fmt([[1, 2], [2, 1], [9999], [1, 9999, 2]]))
    out.append(fmt([[5, 1, 4, 2, 3], [3, 2, 4, 1, 5], [10, 1, 9, 2, 8, 3, 7, 4], [4, 7, 3, 8, 2, 9, 1, 10]]))
    out.append(fmt([r.sample(range(1, 30), r.randint(1, 12)) for _ in range(30)]))
    out.append(fmt([list(range(1, 100)), list(range(9999, 9900, -1)), [k * 50 + (k % 2) * 3000 for k in range(1, 100)]]))
    out.append(fmt([r.sample(range(1, 10000), r.randint(40, 99)) for _ in range(60)]))
    out.append(fmt([r.sample(range(1, 10000), 99) for _ in range(99)]))
    blocks = []
    for _ in range(99):
        # Descending blocks placed in ascending order, and the mirror image.
        h, top = [], 100
        while len(h) < 99:
            width = r.randint(1, 12)
            h += list(range(top + width, top, -1))
            top += width + r.randint(1, 20)
        h = h[:99]
        blocks.append(h if r.random() < 0.5 else h[::-1])
    out.append(fmt(blocks))
    return out
