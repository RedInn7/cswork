LEVEL = '中等'
TAGS = ['图', '二分图', '并查集']
SAMPLES = 1
MAX_N = (10, 2000, 100000)


def scenarios(s):
    data = list(map(int, s.split()))
    out, pos = [], 1
    for _ in range(data[0]):
        n, m = data[pos], data[pos + 1]
        pairs = data[pos + 2:pos + 2 + 2 * m]
        out.append((n, list(zip(pairs[::2], pairs[1::2]))))
        pos += 2 + 2 * m
    return out


def size(s):
    data = scenarios(s)
    return len(data), max(n for n, _ in data), sum(len(e) for _, e in data)


def report(flags):
    return '\n'.join(f'Scenario #{k}:\n{"Suspicious bugs found!" if bad else "No suspicious bugs found!"}'
                     for k, bad in enumerate(flags, 1))


def clash(n, edges):
    # Union-find where side[x] tells whether x differs from its parent.
    parent, side = list(range(n + 1)), [0] * (n + 1)

    def find(x):
        path = []
        while parent[x] != x:
            path.append(x)
            x = parent[x]
        flip = 0
        for y in reversed(path):
            flip ^= side[y]
            side[y], parent[y] = flip, x
        return x

    for a, b in edges:
        ra, rb = find(a), find(b)
        if ra == rb:
            if side[a] == side[b]:
                return True
        else:
            parent[ra] = rb
            side[ra] = side[a] ^ side[b] ^ 1
    return False


def solve(s):
    return report(clash(n, e) for n, e in scenarios(s))


def wrong_first_guess(s):
    # Labels bugs as they first appear and never revisits a label when two groups meet.
    def bad(n, edges):
        label = [0] * (n + 1)
        for a, b in edges:
            if not label[a] and not label[b]:
                label[a], label[b] = 1, 2
            elif not label[a]:
                label[a] = 3 - label[b]
            elif not label[b]:
                label[b] = 3 - label[a]
            elif label[a] == label[b]:
                return True
        return False

    return report(bad(n, e) for n, e in scenarios(s))


def wrong_from_bug_one(s):
    # Colours only the bugs reachable from bug 1 and misses trouble in other groups.
    def bad(n, edges):
        near = [[] for _ in range(n + 1)]
        for a, b in edges:
            near[a].append(b)
            near[b].append(a)
        colour = [0] * (n + 1)
        colour[1] = 1
        todo = [1]
        while todo:
            x = todo.pop()
            for y in near[x]:
                if not colour[y]:
                    colour[y] = 3 - colour[x]
                    todo.append(y)
                elif colour[y] == colour[x]:
                    return True
        return False

    return report(bad(n, e) for n, e in scenarios(s))


def wrong_keeps_state(s):
    # Forgets to clear the union-find between scenarios: bug numbers carry over their old links.
    flags, kept = [], []
    for n, e in scenarios(s):
        kept += e
        flags.append(clash(2000, kept))
    return report(flags)


def fmt(data):
    return f'{len(data)}\n' + ''.join(f'{n} {len(e)}\n' + ''.join(f'{a} {b}\n' for a, b in e) for n, e in data)


def two_sided(r, n, m):
    # m interactions that respect a hidden split of the bugs into two kinds.
    ids = r.sample(range(1, n + 1), n)
    cut = r.randint(1, n - 1)
    left, right = ids[:cut], ids[cut:]
    edges = []
    for _ in range(m):
        pair = [r.choice(left), r.choice(right)]
        r.shuffle(pair)
        edges.append(tuple(pair))
    return edges


def odd_ring(r, n, length):
    ring = r.sample(range(1, n + 1), length)
    return list(zip(ring, ring[1:] + ring[:1]))


def cases(r):
    out = [fmt([(3, [(1, 2), (2, 3), (1, 3)]), (4, [(1, 2), (3, 4)])])]
    out.append(fmt([(1, []), (2, [(1, 2)]), (2, [(2, 1), (1, 2), (1, 2)]), (5, [])]))
    out.append(fmt([(4, [(1, 2), (3, 4), (1, 3)]), (4, [(1, 2), (3, 4), (2, 3), (4, 1)]),
                    (5, [(2, 3), (3, 4), (4, 2)]), (6, [(1, 2), (3, 4), (5, 6), (2, 3), (4, 5), (6, 1)]),
                    (5, [(1, 2), (2, 3), (3, 4), (4, 5), (5, 1)]), (3, [(1, 2), (2, 3)])]))
    small = []
    for k in range(10):
        n = r.randint(2, 9)
        e = two_sided(r, n, r.randint(0, 12))
        if k % 2 and n >= 3:
            e += odd_ring(r, n, r.choice([x for x in (3, 5, 7, 9) if x <= n]))
            r.shuffle(e)
        small.append((n, e))
    out.append(fmt(small))
    mid = []
    for k in range(10):
        n = r.randint(50, 300)
        e = two_sided(r, n, r.randint(n, 4 * n))
        if k % 3 == 0:
            e.insert(r.randrange(len(e)), tuple(r.sample(range(1, n + 1), 2)))
        mid.append((n, e))
    out.append(fmt(mid))
    # A single long path, then the same path closed into an odd and an even ring.
    path = list(range(1, 2001))
    r.shuffle(path)
    line = list(zip(path, path[1:]))
    out.append(fmt([(2000, line), (2000, line[:1998] + [(path[1998], path[0])]), (2000, line + [(path[1999], path[0])])]))
    out.append(fmt([(2000, two_sided(r, 2000, 100000))]))
    big = two_sided(r, 2000, 59999)
    dense = two_sided(r, 2000, 40000)
    out.append(fmt([(2000, big + [tuple(r.sample(range(1, 2001), 2))]), (2000, dense)]))
    return out
