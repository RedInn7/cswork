LEVEL = '困难'
TAGS = ['广度优先搜索', '图', '状态搜索']
SAMPLES = 1
MAX_N = (100, 100, 10, 20, 20000)

STEPS = ((-1, 0), (1, 0), (0, -1), (0, 1))


def mazes(s):
    t = s.split()
    out, pos = [], 0
    while t[pos:pos + 3] != ['0', '0', '0']:
        n, v = int(t[pos]), int(t[pos + 2])
        out.append((t[pos + 3:pos + 3 + n], v))
        pos += 3 + n
    return out


def size(s):
    data = mazes(s)
    return (max(len(g) for g, _ in data), max(len(g[0]) for g, _ in data), max(v for _, v in data),
            len(data), sum(len(g) * len(g[0]) for g, _ in data))


def rescue(grid, power, drop=True, fly_over=True, chain=True, clip=True):
    # Breadth-first search by seconds over (cell, energy). The flags switch single rules off for the wrong solutions.
    n, m = len(grid), len(grid[0])
    cell = ''.join(grid)
    start, goal = cell.index('S'), cell.index('T')
    # seen[c]: energies already held at c. With drop allowed only the largest matters.
    top = [-1] * (n * m)
    seen = set()
    jumped = [[0] * 4 for _ in range(n * m)] if drop else set()
    layer = [(start, power)]
    top[start] = power
    seen.add((start, power))
    time = 0
    while layer:
        if top[goal] >= 0:
            return time
        nxt = []
        for c, p in layer:
            r0, c0 = divmod(c, m)
            for d, (dr, dc) in enumerate(STEPS):
                r, k = r0 + dr, c0 + dc
                if not (0 <= r < n and 0 <= k < m) or grid[r][k] == '#':
                    continue
                todo = [(r, k, p, False)]
                while todo:
                    r, k, q, flown = todo.pop()
                    at = r * m + k
                    if drop:
                        if q > top[at]:
                            top[at] = q
                            nxt.append((at, q))
                    elif (at, q) not in seen:
                        seen.add((at, q))
                        top[at] = max(top[at], q)
                        nxt.append((at, q))
                    if cell[at] != 'E' or not q or (flown and not chain):
                        continue
                    if drop:
                        low, jumped[at][d] = jumped[at][d], max(jumped[at][d], q)
                        tries = range(low + 1, q + 1)
                    elif (at, q, d) in jumped:
                        tries = ()
                    else:
                        jumped.add((at, q, d))
                        tries = (q,)
                    for e in tries:
                        rr, kk = r + dr * e, k + dc * e
                        if not (0 <= rr < n and 0 <= kk < m):
                            if not clip:
                                continue
                            rr, kk = min(max(rr, 0), n - 1), min(max(kk, 0), m - 1)
                        if grid[rr][kk] == '#':
                            continue
                        if not fly_over and any(grid[r + dr * i][k + dc * i] == '#' for i in range(1, max(abs(rr - r), abs(kk - k)))):
                            continue
                        todo.append((rr, kk, e, True))
        layer = nxt
        time += 1
    return -1


def report(s, **rules):
    return '\n'.join(f'Case #{k}: {rescue(g, v, **rules)}' for k, (g, v) in enumerate(mazes(s), 1))


def solve(s):
    return report(s)


def wrong_never_drops(s):
    # Always jumps with every battery it carries and never throws one away.
    return report(s, drop=False)


def wrong_rocks_block(s):
    # Refuses a jump whose flight passes over an obstacle.
    return report(s, fly_over=False)


def wrong_single_jump(s):
    # After landing on another jump point it does not jump again.
    return report(s, chain=False)


def wrong_no_wall_stop(s):
    # Refuses a jump that would be cut short by the outer wall.
    return report(s, clip=False)


def fmt(data):
    return ''.join(f'{len(g)} {len(g[0])} {v}\n' + '\n'.join(g) + '\n' for g, v in data) + '0 0 0\n'


def cases(r):
    def maze(n, m, rock, pad, v=None):
        g = [[r.choices('.#E', (1 - rock - pad, rock, pad))[0] for _ in range(m)] for _ in range(n)]
        a, b = r.sample(range(n * m), 2)
        g[a // m][a % m], g[b // m][b % m] = 'S', 'T'
        return [''.join(row) for row in g], r.randint(0, 10) if v is None else v

    def far(n, m, rock, pad, v):
        # S and T in opposite corners.
        g, _ = maze(n, m, rock, pad)
        g = [row.replace('S', '.').replace('T', '.') for row in g]
        g[0] = 'S.' + g[0][2:]
        g[1] = '..' + g[1][2:]
        g[-2] = g[-2][:-2] + '..'
        g[-1] = g[-1][:-2] + '.T'
        return g, v

    def walls(n, m, v, gap):
        # Full-height obstacle walls every `gap` columns: they can only be crossed by jumping.
        g = [['#' if c % gap == gap - 1 else r.choices('.E', (2, 1))[0] for c in range(m)] for _ in range(n)]
        g[r.randrange(n)][0] = 'S'
        g[r.randrange(n)][m - 2 if (m - 1) % gap == gap - 1 else m - 1] = 'T'
        return [''.join(row) for row in g], v

    out = [fmt([(['T#..', '##..', '....', 'E.ES', '....'], 3), (['SE..E..E#T.'], 3), (['S#T', '...'], 0), (['S#', '#T'], 0)])]
    out.append(fmt([(['ST'], 0), (['S', 'T'], 10), (['S.E#T'], 2), (['S.E#T'], 1), (['SE#T'], 1), (['SE.#T'], 3), (['SE#.T'], 3),
                    (['SE#T.'], 5), (['T.#ES'], 10), (['SE.T#'], 4), (['SE.E.#T'], 2), (['SE.E.#T'], 3), (['SE.E#T'], 2),
                    (['SE#E#T'], 2), (['SEE#T'], 1), (['S', 'E', '#', 'T'], 2), (['T', '#', 'E', 'S'], 9),
                    (['S.E#.', '..##.', '..E.T'], 2), (['SE#T', '.E#.'], 0), (['E#T', 'S#.', 'E#.'], 2)]))
    out.append(fmt([maze(r.randint(1, 4), r.randint(2, 5), 0.25, 0.3, r.randint(0, 3)) for _ in range(20)]))
    out.append(fmt([maze(r.randint(2, 7), r.randint(2, 7), 0.3, 0.3) for _ in range(20)]))
    out.append(fmt([maze(1, r.randint(8, 30), 0.3, 0.4, r.randint(1, 6)) for _ in range(10)] +
                   [maze(r.randint(8, 30), 1, 0.3, 0.4, r.randint(1, 6)) for _ in range(10)]))
    out.append(fmt([walls(r.randint(3, 12), r.randint(10, 40), r.randint(1, 10), r.randint(2, 6)) for _ in range(20)]))
    out.append(fmt([far(r.randint(15, 30), r.randint(15, 30), 0.35, 0.15, r.randint(0, 10)) for _ in range(20)]))
    out.append(fmt([far(100, 100, 0.25, 0.1, 10), far(100, 100, 0.3, 0.03, 3)]))
    out.append(fmt([far(100, 100, 0, 1, 10), far(100, 100, 0, 0.5, 10)]))
    out.append(fmt([walls(100, 100, 10, 7), far(100, 100, 0.2, 0, 0)]))
    snake = [(None, '#' * 99 + '.', None, '.' + '#' * 99)[k % 4] or ''.join(r.choices('.E', (4, 1), k=100)) for k in range(100)]
    snake[0] = 'S' + snake[0][1:]
    snake[-1] = 'T' + snake[-1][1:]
    out.append(fmt([(snake, 10), far(100, 100, 0.1, 0.3, 10)]))
    return out
