LEVEL = '困难'
TAGS = ['图论', 'DFS 树', '贪心', '树状数组']
SAMPLES = 1
MAX_N = (2000, 20000, 4)


def read(s):
    t = list(map(int, s.split()))
    graphs, k = [], 0
    while t[k] or t[k + 1]:
        n, m = t[k], t[k + 1]
        graphs.append((n, [(t[k + 2 + 2 * e], t[k + 3 + 2 * e]) for e in range(m)]))
        k += 2 + 2 * m
    return graphs


def size(s):
    graphs = read(s)
    return max(n for n, _ in graphs), max(len(e) for _, e in graphs), len(graphs)


def rooted(n, edges):
    # Parent, depth and Euler interval of every vertex of the tree given by the first n-1 edges.
    near = [[] for _ in range(n + 1)]
    for x, y in edges[:n - 1]:
        near[x].append(y)
        near[y].append(x)
    parent, depth = [0] * (n + 1), [0] * (n + 1)
    tin, tout = [0] * (n + 1), [0] * (n + 1)
    clock, stack = 0, [(1, 0)]
    tin[1] = 1
    clock = 1
    while stack:
        v, k = stack[-1]
        if k < len(near[v]):
            stack[-1] = (v, k + 1)
            u = near[v][k]
            if u != parent[v]:
                parent[u], depth[u] = v, depth[v] + 1
                clock += 1
                tin[u] = clock
                stack.append((u, 0))
        else:
            tout[v] = clock
            stack.pop()
    return parent, depth, tin, tout


def paths(n, edges, depth):
    # Each non-tree edge as (upper endpoint, lower endpoint).
    return [(x, y) if depth[x] < depth[y] else (y, x) for x, y in edges[n - 1:]]


def fewest(n, edges, order='deep', pick='top'):
    parent, depth, tin, tout = rooted(n, edges)
    todo = paths(n, edges, depth)
    if order == 'deep':
        todo.sort(key=lambda p: -depth[p[0]])
    elif order == 'shallow':
        todo.sort(key=lambda p: depth[p[0]])
    tree = [0] * (n + 2)

    def add(k, d):
        while k <= n + 1:
            tree[k] += d
            k += k & -k

    def get(k):
        total = 0
        while k:
            total += tree[k]
            k -= k & -k
        return total

    chosen = 0
    for top, low in todo:
        if get(tin[low]) > get(tin[top]):
            continue
        cut = low
        if pick == 'top':
            while parent[cut] != top:
                cut = parent[cut]
        add(tin[cut], 1)
        add(tout[cut] + 1, -1)
        chosen += 1
    return chosen


def solve(s):
    return '\n'.join(str(fewest(n, edges)) for n, edges in read(s))


def wrong_every_non_tree_edge(s):
    # Chooses one edge per cycle: the number of non-tree edges.
    return '\n'.join(str(len(edges) - n + 1) for n, edges in read(s))


def wrong_input_order(s):
    # Greedy without sorting the paths by the depth of their upper endpoint.
    return '\n'.join(str(fewest(n, edges, order='input')) for n, edges in read(s))


def wrong_shallow_first(s):
    # Sorts the paths the wrong way round, shallowest upper endpoint first.
    return '\n'.join(str(fewest(n, edges, order='shallow')) for n, edges in read(s))


def wrong_bottom_edge(s):
    # Cuts the lowest tree edge of an uncovered path instead of the topmost one.
    return '\n'.join(str(fewest(n, edges, pick='bottom')) for n, edges in read(s))


def build(r, n, extra, shape):
    # A random rooted tree and non-tree edges between ancestors and descendants only.
    parent = [0, 0]
    for v in range(2, n + 1):
        if shape == 'path':
            parent.append(v - 1)
        elif shape == 'deep':
            parent.append(r.randint(max(1, v - 3), v - 1))
        elif shape == 'broom':
            parent.append(v - 1 if v <= n // 2 else r.randint(n // 2, v - 1))
        else:
            parent.append(r.randint(1, v - 1))
    back = set()
    tries = 0
    while len(back) < extra and tries < 40 * extra + 100:
        tries += 1
        low = r.randint(2, n)
        chain = []
        v = parent[parent[low]]
        while v:
            chain.append(v)
            v = parent[v]
        if chain:
            back.add((r.choice(chain[:r.choice([1, 2, 4, 2000])]), low))
    label = list(range(2, n + 1))
    r.shuffle(label)
    label = [0, 1] + label
    tree = [(label[parent[v]], label[v]) for v in range(2, n + 1)]
    r.shuffle(tree)
    rest = [(label[a], label[b]) for a, b in sorted(back)]
    r.shuffle(rest)
    edges = [(a, b) if r.random() < 0.5 else (b, a) for a, b in tree + rest]
    return n, edges


def fmt(graphs):
    return ''.join(f'{n} {len(e)}\n' + ''.join(f'{x} {y}\n' for x, y in e) for n, e in graphs) + '0 0\n'


def cases(r):
    first = (4, [(1, 2), (4, 2), (3, 2), (1, 3), (4, 1)])
    second = (10, [(1, 2), (2, 9), (1, 3), (3, 4), (4, 10), (3, 5), (5, 7), (5, 8), (3, 6), (9, 1), (1, 10), (1, 6), (7, 3), (8, 3)])
    out = [fmt([first, second])]
    out.append(fmt([(2, [(1, 2)]), (3, [(2, 3), (1, 2)]), (3, [(1, 2), (3, 2), (3, 1)])]))
    out.append(fmt([(5, [(1, 2), (2, 3), (3, 4), (4, 5), (1, 3), (3, 5), (1, 5)]), (5, [(1, 2), (2, 3), (3, 4), (4, 5), (1, 5), (2, 4)])]))
    for n, extra, shape in [(6, 4, 'deep'), (8, 6, 'path'), (9, 8, 'any'), (12, 10, 'deep')]:
        out.append(fmt([build(r, n, extra, shape) for _ in range(4)]))
    out.append(fmt([build(r, 60, 80, 'deep'), build(r, 60, 40, 'broom'), build(r, 200, 300, 'path'), build(r, 300, 200, 'any')]))
    out.append(fmt([build(r, 2000, 0, 'any'), build(r, 2000, 1500, 'any'), build(r, 2000, 3000, 'deep')]))
    out.append(fmt([build(r, 2000, 18001, shape) for shape in ('path', 'deep', 'broom', 'deep')]))
    out.append(fmt([build(r, 2000, 18001, 'path'), build(r, 1500, 18501, 'broom'), build(r, 700, 19301, 'path'), build(r, 2000, 5000, 'deep')]))
    return out
