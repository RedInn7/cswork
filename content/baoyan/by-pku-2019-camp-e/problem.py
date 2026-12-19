LEVEL = '中等'
TAGS = ['模拟', '深度优先搜索', '连通块']
SAMPLES = 1
MAX_N = (50, 10)

SIX = ((0, -1), (0, 1), (-1, -1), (-1, 0), (1, 0), (1, 1))
SKEWED = ((0, -1), (0, 1), (-1, 0), (-1, 1), (1, -1), (1, 0))


def datasets(s):
    t = list(map(int, s.split()))
    out, at = [], 0
    while t[at]:
        n, c = t[at], t[at + 1]
        at += 2
        rows = []
        for i in range(1, n + 1):
            rows.append(t[at:at + i])
            at += i
        out.append((n, c, rows))
    return out


def size(s):
    d = datasets(s)
    return len(d), max(n for n, _, _ in d)


def score(n, c, rows, dirs, lose=True):
    # Score of the position after the stone has been placed.
    seen = [[False] * (i + 1) for i in range(n)]
    total = 0
    for i in range(n):
        for j in range(i + 1):
            if rows[i][j] == 0 or seen[i][j]:
                continue
            who = rows[i][j]
            seen[i][j] = True
            todo, count, free = [(i, j)], 0, False
            while todo:
                a, b = todo.pop()
                count += 1
                for da, db in dirs:
                    x, y = a + da, b + db
                    if not (0 <= x < n and 0 <= y <= x):
                        continue
                    if rows[x][y] == 0:
                        free = True
                    elif rows[x][y] == who and not seen[x][y]:
                        seen[x][y] = True
                        todo.append((x, y))
            if not free:
                if who != c:
                    total += count
                elif lose:
                    total -= count
    return total


def best(n, c, rows, start=None, dirs=SIX, lose=True):
    top = start
    for i in range(n):
        for j in range(i + 1):
            if rows[i][j] == 0:
                rows[i][j] = c
                got = score(n, c, rows, dirs, lose)
                rows[i][j] = 0
                if top is None or got > top:
                    top = got
    return top


def run(s, **kw):
    return '\n'.join(str(best(n, c, rows, **kw)) for n, c, rows in datasets(s))


def solve(s):
    return run(s)


def wrong_from_zero(s):
    # Starts the maximum at 0, so a forced losing move is reported as 0.
    return run(s, start=0)


def wrong_no_loss(s):
    # Counts captured stones of other players but never subtracts the player's own removed stones.
    return run(s, lose=False)


def wrong_neighbours(s):
    # Uses (i-1, j+1) and (i+1, j-1) as neighbours instead of (i-1, j-1) and (i+1, j+1).
    return run(s, dirs=SKEWED)


def fmt(boards):
    out = []
    for c, rows in boards:
        n = len(rows)
        out.append(f'{n} {c}')
        out += [' ' * (n - 1 - i) + ' '.join(map(str, row)) for i, row in enumerate(rows)]
    return '\n'.join(out) + '\n0 0\n'


def tri(text):
    return [list(map(int, row.split())) for row in text.split('/')]


def cases(r):
    def rand(n, players, empty):
        rows = [[0 if r.random() < empty else r.choice(players) for _ in range(i + 1)] for i in range(n)]
        if all(v for row in rows for v in row):
            i = r.randrange(n)
            rows[i][r.randrange(i + 1)] = 0
        return (r.randint(1, 9) if r.random() < 0.2 else r.choice(players), rows)

    sample = [
        (4, '2/2 3/1 0 4/1 1 4 0'), (5, '2/2 3/3 0 4/1 1 4 0'), (1, '2/2 3/3 0 4/1 1 4 0'),
        (1, '1/1 1/1 1 1/1 1 1 0'), (2, '1/1 1/1 1 1/1 1 1 0'), (1, '0/2 2/5 0 7/0 5 7 0'),
        (2, '0/0 3/1 0 4/0 1 0 4'), (3, '0/3 3/3 2 3/0 3 0 3'), (2, '0/3 3/3 2 3/0 3 0 3'),
        (1, '1/1 2/1 1 0/6 7 6 8/0 7 6 8 2/6 6 7 2 2 0'), (9, '0/0 0/0 0 0/0 0 0 0/0 0 0 0 0'),
        (3, '3/3 2/4 3 2/4 4 0 3/3 3 3 0 3'),
    ]
    out = [fmt([(c, tri(t)) for c, t in sample])]
    out.append(fmt([(1, tri('0/0 0/0 0 0'))]))
    out.append(fmt([(7, tri('7/7 7/7 0 7')), (7, tri('3/3 3/3 0 3')), (2, tri('1/0 1/2 2 2')), (5, tri('0/4 4/4 4 4'))]))
    out.append(fmt([rand(r.randint(3, 5), r.sample(range(1, 10), r.randint(1, 3)), r.choice((0.1, 0.2, 0.3))) for _ in range(40)]))
    out.append(fmt([rand(r.randint(3, 6), r.sample(range(1, 10), 2), 0.08) for _ in range(50)]))
    out.append(fmt([rand(r.randint(6, 10), r.sample(range(1, 10), r.randint(2, 4)), r.choice((0.05, 0.1, 0.15))) for _ in range(50)]))
    out.append(fmt([rand(10, r.sample(range(1, 10), r.randint(1, 9)), r.choice((0.02, 0.06, 0.12, 0.5))) for _ in range(50)]))
    full = [[1] * (i + 1) for i in range(10)]
    full[9][9] = 0
    ring = [[2] * (i + 1) for i in range(10)]
    ring[5][2] = 0
    out.append(fmt([(1, full), (3, [row[:] for row in full]), (2, ring), (9, [[0] * (i + 1) for i in range(10)])]))
    return out
