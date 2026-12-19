LEVEL = '中等'
TAGS = ['并查集', '带权并查集']
SAMPLES = 1
MAX_N = (50000, 70000)


def read(s):
    t = list(map(int, s.split()))
    return t[0], [tuple(t[k:k + 3]) for k in range(2, 2 + 3 * t[1], 3)]


def size(s):
    n, talk = read(s)
    return n, len(talk)


def lies(n, talk, in_range=lambda n, x, y: x <= n and y <= n, slots=None):
    # rel[v]: kind of v minus kind of parent[v], modulo 3 (kinds numbered so that k eats k + 1).
    parent = list(range((slots or n) + 1))
    rel = [0] * len(parent)

    def find(v):
        path = []
        while parent[v] != v:
            path.append(v)
            v = parent[v]
        total = 0
        for u in reversed(path):
            total = (total + rel[u]) % 3
            rel[u], parent[u] = total, v
        return v

    false = 0
    for d, x, y in talk:
        if not in_range(n, x, y):
            false += 1
            continue
        want = d - 1  # kind of y minus kind of x
        rx, ry = find(x), find(y)
        if rx == ry:
            false += (rel[y] - rel[x]) % 3 != want
        else:
            parent[ry] = rx
            rel[ry] = (rel[x] + want - rel[y]) % 3
    return false


def solve(s):
    return str(lies(*read(s)))


def wrong_checks_x_only(s):
    # Tests only X against N; an oversized Y is treated as one more animal.
    return str(lies(*read(s), in_range=lambda n, x, y: x <= n, slots=99999))


def wrong_same_kind_only(s):
    # For "X eats Y" only notices when X and Y are known to be the same kind, not when Y eats X.
    n, talk = read(s)
    parent = list(range(3 * n + 3))

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    def join(a, b):
        parent[find(a)] = find(b)

    false = 0
    for d, x, y in talk:
        if x > n or y > n:
            false += 1
        elif d == 1:
            if find(x) == find(y + n) or find(x) == find(y + 2 * n):
                false += 1
            else:
                for k in range(3):
                    join(x + k * n, y + k * n)
        elif find(x) == find(y):
            false += 1
        else:
            for k in range(3):
                join(x + k * n, y + (k + 1) % 3 * n)
    return str(false)


def fmt(n, talk):
    return f'{n} {len(talk)}\n' + ''.join(f'{d} {x} {y}\n' for d, x, y in talk)


def cases(r):
    def mixed(n, k, truth=0.7, over=0.02, top=99999):
        # Statements drawn from a hidden assignment, some of them deliberately wrong.
        kind = [r.randrange(3) for _ in range(n + 1)]
        talk = []
        for _ in range(k):
            x, y = r.randint(1, n), r.randint(1, n)
            if r.random() < over:
                if r.random() < 0.5:
                    x = r.randint(n + 1, top)
                else:
                    y = r.randint(n + 1, top)
                talk.append((r.randint(1, 2), x, y))
            elif r.random() < truth:
                diff = (kind[y] - kind[x]) % 3
                if diff == 0:
                    talk.append((1, x, y))
                elif diff == 1:
                    talk.append((2, x, y))
                else:
                    talk.append((2, y, x))
            else:
                talk.append((r.randint(1, 2), x, y))
        return fmt(n, talk)

    out = [fmt(100, [(1, 101, 1), (2, 1, 2), (2, 2, 3), (2, 3, 3), (1, 1, 3), (2, 3, 1), (1, 5, 5)])]
    out.append(fmt(1, []))
    out.append(fmt(1, [(1, 1, 1), (2, 1, 1), (1, 1, 2), (2, 2, 1), (1, 2, 2)]))
    out.append(fmt(3, [(2, 1, 2), (2, 2, 1), (2, 2, 3), (2, 1, 3), (2, 3, 1), (1, 1, 3), (1, 3, 4), (1, 4, 4)]))
    out.append(fmt(4, [(1, 1, 2), (2, 1, 2), (2, 2, 3), (1, 3, 4), (2, 4, 1), (2, 1, 4), (2, 3, 2), (1, 2, 5)]))
    for n, k, truth in [(3, 10, 0.3), (4, 15, 0.4), (5, 20, 0.5), (6, 30, 0.5), (10, 60, 0.6), (50, 300, 0.7), (1000, 5000, 0.8)]:
        out.append(mixed(n, k, truth, 0.1, n + 5))
    out.append(mixed(50000, 70000, 0.9, 0.02))
    out.append(mixed(20000, 70000, 0.7, 0.05))
    out.append(mixed(300, 70000, 0.98, 0.01, 400))
    # One long chain, then statements about its far ends.
    n = 50000
    talk = [(2, v, v + 1) for v in range(1, 40001)]
    for _ in range(30000):
        talk.append((r.randint(1, 2), r.randint(1, 40001), r.randint(1, 40001)))
    out.append(fmt(n, talk))
    return out
