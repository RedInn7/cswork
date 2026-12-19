LEVEL = '简单'
TAGS = ['数组', '模拟']
SAMPLES = 1
MAX_N = 2999


def read(s):
    n, *a = map(int, s.split())
    return a[:n]


def say(ok):
    return 'Jolly' if ok else 'Not jolly'


def solve(s):
    a = read(s)
    n = len(a)
    seen = [False] * n
    for x, y in zip(a, a[1:]):
        d = abs(x - y)
        if not 1 <= d < n or seen[d]:
            return say(False)
        seen[d] = True
    return say(True)


def wrong_range_only(s):
    # Checks that every difference is within 1..n-1 but not that they are all different.
    a = read(s)
    return say(all(1 <= abs(x - y) < len(a) for x, y in zip(a, a[1:])))


def wrong_no_abs(s):
    # Forgets the absolute value, so a downward jump never matches.
    a = read(s)
    return say(sorted(y - x for x, y in zip(a, a[1:])) == list(range(1, len(a))))


def wrong_sum(s):
    # Only compares the sum of the differences with 1 + 2 + ... + (n-1).
    a = read(s)
    return say(sum(abs(x - y) for x, y in zip(a, a[1:])) == len(a) * (len(a) - 1) // 2)


def fmt(a):
    return f'{len(a)} {" ".join(map(str, a))}\n'


def walk(r, diffs, start=0):
    # Builds a sequence whose adjacent differences are the given ones, with random signs.
    a = [start]
    for d in diffs:
        a.append(a[-1] + (d if r.random() < 0.5 else -d))
    return a


def cases(r):
    out = [fmt([1, 4, 2, 3])]
    out += [fmt(a) for a in ([7], [-1000000000], [5, 6], [6, 5], [5, 5], [5, 7], [1, 3, 1, 3], [1, 2, 4, 7, 11],
                             [11, 7, 4, 2, 1], [1, 2, 4, 7, 10], [3, 3, 3], [0, 2, 3, 3], [1, 3, 2, 4],
                             [-1000000000, 1000000000], [1000000000, -1000000000, 1000000000], [-2, -5, -4, -6])]
    for n in (6, 20, 300, 2999):
        diffs = list(range(1, n))
        r.shuffle(diffs)
        out.append(fmt(walk(r, diffs, r.randint(-10 ** 6, 10 ** 6))))
    # Zigzag 1, n, 2, n-1, ...: the differences run n-1, n-2, ..., 1.
    zig = [k // 2 + 1 if k % 2 == 0 else 2999 - k // 2 for k in range(2999)]
    out.append(fmt(zig))
    out.append(fmt(zig[:-1] + [zig[-2]]))
    for n in (8, 500, 2999):
        diffs = list(range(1, n))
        r.shuffle(diffs)
        k = r.randrange(n - 1)
        diffs[k] = diffs[k - 1]
        out.append(fmt(walk(r, diffs)))
    # Same sum as 1..n-1, but one value lowered and another raised.
    diffs = list(range(1, 2999))
    diffs[10] -= 1
    diffs[20] += 1
    r.shuffle(diffs)
    out.append(fmt(walk(r, diffs)))
    out.append(fmt([4, 5, 7, 10, 14, 19]))
    out.append(fmt(list(range(2999))))
    out.append(fmt([r.randint(-10 ** 9, 10 ** 9) for _ in range(2999)]))
    return out
