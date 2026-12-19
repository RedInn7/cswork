from collections import deque

LEVEL = '困难'
TAGS = ['图论', '广度优先搜索', '最短路']
SAMPLES = 1
MAX_N = (10, 100, 100)
FAR = 10 ** 9
STEP = {'R': (1, 0), 'L': (-1, 0), 'U': (0, 1), 'D': (0, -1)}


def mazes(s):
    t = s.split()
    out, i = [], 1
    for _ in range(int(t[0])):
        w, h, path, m = int(t[i]), int(t[i + 1]), t[i + 2], int(t[i + 3])
        i += 4
        walls = [tuple(map(int, t[i + 4 * k:i + 4 * k + 4])) for k in range(m)]
        i += 4 * m
        out.append((w, h, path, walls))
    return out


def edge(w, x1, y1, x2, y2):
    # Cell (x, y) is y * w + x; edge 2c joins c and c + 1, edge 2c + 1 joins c and c + w.
    a, b = y1 * w + x1, y2 * w + x2
    return 2 * min(a, b) + (abs(a - b) != 1)


def trace(w, path):
    x = y = 0
    cells = [0]
    for c in path:
        x, y = x + STEP[c][0], y + STEP[c][1]
        cells.append(y * w + x)
    return cells


def bfs(w, h, shut, start):
    dist = [FAR] * (w * h)
    dist[start] = 0
    queue = deque([start])
    while queue:
        c = queue.popleft()
        d = dist[c] + 1
        x = c % w
        if x + 1 < w and dist[c + 1] == FAR and not shut[2 * c]:
            dist[c + 1] = d
            queue.append(c + 1)
        if x and dist[c - 1] == FAR and not shut[2 * c - 2]:
            dist[c - 1] = d
            queue.append(c - 1)
        if c + w < w * h and dist[c + w] == FAR and not shut[2 * c + 1]:
            dist[c + w] = d
            queue.append(c + w)
        if c >= w and dist[c - w] == FAR and not shut[2 * (c - w) + 1]:
            dist[c - w] = d
            queue.append(c - w)
    return dist


def judge(w, h, path, walls, unique=True, needed=True, far=FAR):
    cells = trace(w, path)
    shut = bytearray(2 * w * h)
    for x1, y1, x2, y2 in walls:
        shut[edge(w, x1, y1, x2, y2)] = 1
    length = len(path)
    for a, b in zip(cells, cells[1:]):
        if shut[2 * min(a, b) + (abs(a - b) != 1)]:
            return False
    ds = [far if d == FAR else d for d in bfs(w, h, shut, 0)]
    de = [far if d == FAR else d for d in bfs(w, h, shut, cells[-1])]
    if ds[cells[-1]] != length:
        return False
    if unique:
        on = bytearray(w * h)
        for c in cells:
            on[c] = 1
        # Another route of the same length has to leave the given cells somewhere.
        if any(not on[c] and ds[c] >= 0 <= de[c] and ds[c] + de[c] <= length for c in range(w * h)):
            return False
    if needed:
        for x1, y1, x2, y2 in walls:
            a, b = y1 * w + x1, y2 * w + x2
            # Opening the wall must create a route no longer than the given one.
            if ds[a] + de[b] >= length and ds[b] + de[a] >= length:
                return False
    return True


def solve(s):
    return '\n'.join('CORRECT' if judge(*m) else 'INCORRECT' for m in mazes(s))


def wrong_redundant_walls(s):
    # Checks that the route is the only shortest one, but never looks for walls that could go.
    return '\n'.join('CORRECT' if judge(*m, needed=False) else 'INCORRECT' for m in mazes(s))


def wrong_length_only(s):
    # Compares the shortest distance with the route length, missing other routes of that length.
    return '\n'.join('CORRECT' if judge(*m, unique=False) else 'INCORRECT' for m in mazes(s))


def wrong_unreached(s):
    # Leaves unreached cells at distance -1 and adds them up as they are when testing a wall,
    # so a wall beside a sealed-off area looks necessary.
    return '\n'.join('CORRECT' if judge(*m, far=-1) else 'INCORRECT' for m in mazes(s))


def fmt(ms):
    rows = [str(len(ms))]
    for w, h, path, walls in ms:
        rows += [f'{w} {h}', path, str(len(walls))] + [' '.join(map(str, q)) for q in walls]
    return '\n'.join(rows) + '\n'


def cases(r):
    def stroll(w, h, steps):
        # A random walk that never revisits a cell and tends to keep its direction.
        x = y = 0
        seen, path = {(0, 0)}, ''
        while len(path) < steps:
            moves = [c for c, (dx, dy) in STEP.items()
                     if 0 <= x + dx < w and 0 <= y + dy < h and (x + dx, y + dy) not in seen]
            if not moves:
                break
            c = path[-1] if path and path[-1] in moves and r.random() < 0.6 else r.choice(moves)
            x, y = x + STEP[c][0], y + STEP[c][1]
            seen.add((x, y))
            path += c
        return path

    def unpack(w, e):
        c = e // 2
        d = w if e % 2 else c + 1
        return (c % w, c // w, d % w, d // w) if e % 2 == 0 else (c % w, c // w, c % w, c // w + 1)

    def fence(w, h, path):
        # Every edge that touches the route, the route's own steps excepted.
        cells = trace(w, path)
        own = {2 * min(a, b) + (abs(a - b) != 1) for a, b in zip(cells, cells[1:])}
        out = set()
        for c in cells:
            x = c % w
            if x + 1 < w:
                out.add(2 * c)
            if x:
                out.add(2 * c - 2)
            if c + w < w * h:
                out.add(2 * c + 1)
            if c >= w:
                out.add(2 * (c - w) + 1)
        return sorted(out - own), own

    def spread(w, h, shut, dist, start):
        # Distances can only drop after a wall is opened: push the drop outwards.
        queue = deque([start])
        while queue:
            c = queue.popleft()
            d = dist[c] + 1
            x = c % w
            for nb, e, inside in ((c + 1, 2 * c, x + 1 < w), (c - 1, 2 * c - 2, x > 0),
                                  (c + w, 2 * c + 1, c + w < w * h), (c - w, 2 * (c - w) + 1, c >= w)):
                if inside and not shut[e] and dist[nb] > d:
                    dist[nb] = d
                    queue.append(nb)

    def tight(w, h, path, extra=0):
        # Starts from the fence (plus a few stray walls) and opens every wall that can go.
        cells = trace(w, path)
        walls, own = fence(w, h, path)
        for _ in range(extra):
            c = r.randrange(w * h)
            e = 2 * c + r.randrange(2)
            if (c % w + 1 < w if e % 2 == 0 else c + w < w * h) and e not in own and e not in walls:
                walls.append(e)
        r.shuffle(walls)
        shut = bytearray(2 * w * h)
        for e in walls:
            shut[e] = 1
        ds, de = bfs(w, h, shut, 0), bfs(w, h, shut, cells[-1])
        keep = []
        for e in walls:
            a = e // 2
            b = a + (w if e % 2 else 1)
            if ds[a] + de[b] < len(path) or ds[b] + de[a] < len(path):
                keep.append(e)
                continue
            shut[e] = 0
            for dist in (ds, de):
                lo, hi = (a, b) if dist[a] < dist[b] else (b, a)
                if dist[lo] + 1 < dist[hi]:
                    dist[hi] = dist[lo] + 1
                    spread(w, h, shut, dist, hi)
        return keep

    def stray(w, h, taken):
        while True:
            c = r.randrange(w * h)
            e = 2 * c + r.randrange(2)
            if (c % w + 1 < w if e % 2 == 0 else c + w < w * h) and e not in taken:
                return e

    def maze(w, h, steps, kind, path=None):
        path = path or stroll(w, h, steps)
        if kind == 'fence':
            walls = fence(w, h, path)[0]
        else:
            walls = tight(w, h, path, extra=r.choice([0, 0, 3]))
            if kind == 'missing' and walls:
                walls.pop(r.randrange(len(walls)))
            elif kind == 'spare':
                walls.append(stray(w, h, set(walls)))
            elif kind == 'random':
                walls = list({stray(w, h, ()) for _ in range(r.randint(0, len(walls) + 2))})
        r.shuffle(walls)
        out = []
        for e in walls:
            q = unpack(w, e)
            out.append(q if r.random() < 0.5 else q[2:] + q[:2])
        return w, h, path, out

    first = [(0, 0, 0, 1), (1, 0, 1, 1), (2, 0, 2, 1), (2, 1, 3, 1), (3, 0, 4, 0), (3, 1, 4, 1), (3, 2, 4, 2),
             (3, 2, 3, 3), (2, 2, 2, 3), (4, 2, 4, 3), (0, 3, 0, 4), (1, 3, 1, 4), (2, 3, 2, 4), (3, 3, 3, 4),
             (4, 3, 4, 4), (5, 3, 5, 4), (5, 3, 6, 3), (5, 2, 6, 2), (6, 1, 6, 2)]
    out = [fmt([(8, 5, 'RRRUULLURRRRDDRRUUU', first), (4, 3, 'RRRUU', [(2, 2, 3, 2), (2, 2, 2, 1)])])]
    out.append(fmt([(2, 1, 'R', []), (1, 2, 'U', []), (5, 1, 'RRRR', []), (5, 1, 'RR', [(3, 0, 4, 0)]),
                    (2, 2, 'R', []), (2, 2, 'UR', [(0, 0, 1, 0)]), (2, 2, 'UR', []), (2, 2, 'URD', [(0, 0, 1, 0)]),
                    (2, 2, 'URD', [(0, 0, 1, 0), (0, 1, 1, 1)]), (3, 3, 'RRUU', [(0, 0, 0, 1), (1, 0, 1, 1)])]))
    kinds = ['tight', 'tight', 'missing', 'spare', 'fence', 'random']
    for w, h, steps in [(3, 3, 6), (4, 4, 10), (5, 4, 12), (6, 6, 20), (8, 5, 25), (10, 10, 40), (12, 9, 70)]:
        out.append(fmt([maze(w, h, r.randint(1, steps), r.choice(kinds)) for _ in range(10)]))
    out.append(fmt([maze(20, 20, 150, k) for k in ['tight', 'spare', 'missing', 'fence', 'tight', 'tight']]))
    out.append(fmt([maze(100, 100, 400, 'tight'), maze(100, 100, 300, 'spare'), maze(100, 100, 300, 'missing'),
                    maze(100, 100, 250, 'fence'), maze(100, 100, 200, 'tight'), maze(100, 100, 6, 'tight'),
                    maze(100, 1, 99, 'tight'), maze(1, 100, 99, 'spare'), maze(100, 100, 150, 'random'),
                    maze(100, 100, 250, 'tight')]))
    snake = 'U'.join(('R' if k % 2 == 0 else 'L') * 99 for k in range(100))
    out.append(fmt([maze(100, 100, 0, 'tight', snake), maze(100, 100, 0, 'missing', snake)]
                   + [maze(r.randint(2, 30), r.randint(2, 30), 200, r.choice(kinds)) for _ in range(8)]))
    return out
