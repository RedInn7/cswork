from math import comb, perm

LEVEL = '中等'
TAGS = ['树', '递归', '组合数学']
SAMPLES = 1
MAX_N = (100, 20, 26)


def groups(s):
    t = s.split()
    return [(int(t[k]), t[k + 1], t[k + 2]) for k in range(0, len(t) - 1, 3)]


def size(s):
    g = groups(s)
    return len(g), max(m for m, _, _ in g), max(len(pre) for _, pre, _ in g)


def child_counts(pre, post):
    # The number of children of every node, found by cutting the pre-order into subtrees.
    counts, spans = [], [(0, 0, len(pre))]  # (start in pre, start in post, size)
    while spans:
        a, b, n = spans.pop()
        a, kids, left = a + 1, 0, n - 1
        while left:
            sub = post.index(pre[a], b) - b + 1
            spans.append((a, b, sub))
            a, b, left, kids = a + sub, b + sub, left - sub, kids + 1
        counts.append(kids)
    return counts


def product(values):
    total = 1
    for v in values:
        total *= v
    return total


def answer(s, ways):
    return '\n'.join(str(ways(m, child_counts(pre, post))) for m, pre, post in groups(s))


def solve(s):
    return answer(s, lambda m, counts: product(comb(m, c) for c in counts))


def wrong_binary_only(s):
    # Remembers the binary case: every node with a single child doubles the answer, m is ignored.
    return answer(s, lambda m, counts: 2 ** counts.count(1))


def wrong_permutations(s):
    # Lets the children take their slots in any order: m! / (m - c)! instead of C(m, c).
    return answer(s, lambda m, counts: product(perm(m, c) for c in counts))


def wrong_root_only(s):
    # Places the children of the root and forgets to recurse into the subtrees.
    return answer(s, lambda m, counts: comb(m, counts[0]))


def line(m, parent):
    # parent[v] < v; children are visited in increasing order.
    n = len(parent)
    kids = [[] for _ in range(n)]
    for v in range(1, n):
        kids[parent[v]].append(v)
    pre, post, stack = [], [], [(0, False)]
    while stack:
        v, done = stack.pop()
        if done:
            post.append(v)
            continue
        pre.append(v)
        stack.append((v, True))
        stack.extend((c, False) for c in reversed(kids[v]))
    return m, pre, post


def tree(r, n, m, pick):
    # A random tree of n nodes with at most m children per node whose answer fits 32 bits. It
    # follows the shape `pick` while that keeps the answer in range and otherwise takes the parent
    # that keeps the answer smallest; each restart trusts the shape half as much.
    follow = 1.0
    while True:
        parent, deg, total = [0], [0] * n, 1
        for v in range(1, n):
            grown = [total // comb(m, deg[p]) * comb(m, deg[p] + 1) if deg[p] < m else 2 ** 31 for p in range(v)]
            p = pick(v)
            if r.random() >= follow or grown[p] >= 2 ** 31:
                p = min(range(v), key=lambda q: (grown[q], r.random()))
            total = grown[p]
            if total >= 2 ** 31:
                break
            deg[p] += 1
            parent.append(p)
        else:
            _, pre, post = line(m, parent)
            names = r.sample('abcdefghijklmnopqrstuvwxyz'[:n], n)
            return f'{m} {"".join(names[v] for v in pre)} {"".join(names[v] for v in post)}'
        follow /= 2


def fmt(lines):
    return '\n'.join(lines) + '\n0\n'


def cases(r):
    out = [fmt(['2 abc cba', '2 abc bca', '10 abc bca', '13 abejkcfghid jkebfghicda'])]
    out.append(fmt(['1 a a']))
    out.append(fmt(['20 a a', '1 ab ba', '20 ab ba', '3 abc cba', '3 abc bca', '3 abcd bcda']))
    out.append(fmt(['2 abcdefghijklmnopqrstuvwxyz zyxwvutsrqponmlkjihgfedcba', '1 abcdefghijklmnopqrstuvwxyz zyxwvutsrqponmlkjihgfedcba',
                    '20 abcdefghijklmnopqrstu bcdefghijklmnopqrstua', '20 abcdefgh hgfedcba', '2 abcdefg cdbfgea']))
    shapes = [lambda v: r.randrange(v), lambda v: v - 1, lambda v: 0, lambda v: max(0, v - r.randint(1, 3)), lambda v: (v - 1) // 2]
    out.append(fmt([tree(r, r.randint(1, 6), r.randint(1, 4), shapes[0]) for _ in range(20)]))
    out.append(fmt([tree(r, r.randint(2, 12), r.randint(2, 6), r.choice(shapes)) for _ in range(40)]))
    out.append(fmt([tree(r, r.randint(10, 26), r.randint(1, 3), r.choice(shapes)) for _ in range(60)]))
    out.append(fmt([tree(r, 26, m, shapes[k % 5]) for k, m in enumerate(range(1, 21))]))
    out.append(fmt([tree(r, r.randint(1, 26), r.randint(1, 20), r.choice(shapes)) for _ in range(100)]))
    out.append(fmt([tree(r, 26, 20, r.choice(shapes)) for _ in range(100)]))
    return out
