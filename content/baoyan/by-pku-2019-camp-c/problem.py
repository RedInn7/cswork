LEVEL = '中等'
TAGS = ['广度优先搜索', '双向搜索']
SAMPLES = 1
MAX_N = (100, 1000)
LIMIT = 25
FORWARD = 15


def queries(s):
    t = list(map(int, s.split()))
    out = []
    for i in range(0, len(t) - 1, 2):
        if t[i] == 0 and t[i + 1] == 0:
            break
        out.append((t[i], t[i + 1]))
    return out


def size(s):
    q = queries(s)
    return len(q), max(max(p) for p in q)


def route(n, m):
    # Exact distance to m for every cell within LIMIT - FORWARD moves of it.
    back = {m: 0}
    cur = [m]
    for d in range(1, LIMIT - FORWARD + 1):
        nxt = []
        for v in cur:
            for w in ((v // 3,) if v % 3 == 0 else ()) + (2 * v, 2 * v + 1):
                if w not in back:
                    back[w] = d
                    nxt.append(w)
        cur = nxt
    # Breadth-first layers from n.
    layers = [{n}]
    seen = {n}
    for _ in range(FORWARD):
        lay = set()
        for v in layers[-1]:
            for w in (3 * v, v // 2):
                if w and w not in seen:
                    seen.add(w)
                    lay.add(w)
        layers.append(lay)
    k = min((d + back[v] for d, lay in enumerate(layers) for v in lay if v in back), default=LIMIT + 1)
    if k > LIMIT:
        return None
    # Cells of each layer that lie on some shortest route.
    top = min(k, FORWARD)
    good = [set() for _ in range(top + 1)]
    good[top] = {v for v in layers[top] if back.get(v) == k - top}
    for d in range(top - 1, -1, -1):
        good[d] = {v for v in layers[d] if 3 * v in good[d + 1] or v // 2 in good[d + 1]}
    v, path = n, []
    for d in range(top):
        if 3 * v in good[d + 1]:
            v *= 3
            path.append('H')
        else:
            v //= 2
            path.append('O')
    for left in range(k - top, 0, -1):
        if back.get(3 * v) == left - 1:
            v *= 3
            path.append('H')
        else:
            v //= 2
            path.append('O')
    return ''.join(path)


def bfs(n, m, moves, cap=None):
    if n == m:
        return ''
    seen = {n}
    cur = [(n, '')]
    for d in range(1, LIMIT + 1):
        nxt = []
        for v, p in cur:
            for ch in moves:
                w = 3 * v if ch == 'H' else v // 2
                if w == 0 or w in seen or (w >> (LIMIT - d)) > m or (cap and w > cap):
                    continue
                if w == m:
                    return p + ch
                seen.add(w)
                nxt.append((w, p + ch))
        cur = nxt
    raise ValueError('unreachable')


def show(paths):
    return '\n'.join(f'{len(p)}\n{p}' for p in paths)


def solve(s):
    return show(route(n, m) for n, m in queries(s))


def wrong_o_first(s):
    # Tries O before H, so among shortest sequences it keeps the largest instead of the smallest.
    return show(bfs(n, m, 'OH') for n, m in queries(s))


def wrong_capped(s):
    # Sizes the visited array for cells up to 1000 and never searches beyond it.
    return show(bfs(n, m, 'HO', 1000) for n, m in queries(s))


def wrong_capped_wide(s):
    # Same mistake with a roomier bound: routes that climb past 100000 are missed.
    return show(bfs(n, m, 'HO', 100000) for n, m in queries(s))


def fmt(q):
    return ''.join(f'{n} {m}\n' for n, m in q) + '0 0\n'


def cases(r):
    def pick(count, lo, hi, least=0):
        q = []
        while len(q) < count:
            n, m = r.randint(lo, hi), r.randint(lo, hi)
            p = route(n, m)
            if p is not None and len(p) >= least:
                q.append((n, m))
        return q

    out = [fmt([(1, 6)])]
    out.append(fmt([(1, 1), (1, 3), (2, 1), (1000, 1000), (1000, 500), (333, 999), (1, 2), (3, 2)]))
    out.append(fmt([(n, m) for n in range(1, 11) for m in range(1, 11) if route(n, m) is not None][:100]))
    out.append(fmt(pick(40, 1, 60)))
    out.append(fmt(pick(60, 1, 1000)))
    out.append(fmt(pick(30, 1, 1000, 22)))
    out.append(fmt(pick(20, 1, 1000, 25)))
    out.append(fmt(pick(99, 500, 1000) + [(1000, 1)]))
    return out
