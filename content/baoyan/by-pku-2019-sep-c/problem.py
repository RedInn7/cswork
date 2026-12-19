from collections import deque

LEVEL = '简单'
TAGS = ['广度优先搜索', '网格']
SAMPLES = 1
MAX_N = (40, 40)
CROSS = ((1, 0), (-1, 0), (0, 1), (0, -1))


def read(s):
    t = s.split()
    return t[2:2 + int(t[0])]


def bfs(g, moves):
    rows, cols = len(g), len(g[0])
    dist = {(0, 0): 1}
    queue = deque([(0, 0)])
    while queue:
        i, j = queue.popleft()
        for di, dj in moves:
            a, b = i + di, j + dj
            if 0 <= a < rows and 0 <= b < cols and g[a][b] == '.' and (a, b) not in dist:
                dist[a, b] = dist[i, j] + 1
                queue.append((a, b))
    return dist[rows - 1, cols - 1]


def solve(s):
    return str(bfs(read(s), CROSS))


def wrong_counts_moves(s):
    # Counts the moves instead of the cells, leaving out the starting cell.
    return str(bfs(read(s), CROSS) - 1)


def wrong_diagonal(s):
    # Also lets the walk step diagonally.
    return str(bfs(read(s), CROSS + ((1, 1), (1, -1), (-1, 1), (-1, -1))))


def wrong_right_down(s):
    # Only ever moves right or down, so it misses routes that have to turn back.
    g = read(s)
    rows, cols = len(g), len(g[0])
    ok = [[False] * cols for _ in range(rows)]
    for i in range(rows):
        for j in range(cols):
            ok[i][j] = g[i][j] == '.' and (i == j == 0 or (i > 0 and ok[i - 1][j]) or (j > 0 and ok[i][j - 1]))
    return str(rows + cols - 1 if ok[-1][-1] else -1)


def fmt(g):
    return f'{len(g)} {len(g[0])}\n' + ''.join(row + '\n' for row in g)


def reachable(g):
    try:
        bfs(g, CROSS)
        return True
    except KeyError:
        return False


def scatter(r, rows, cols, density):
    while True:
        g = [''.join('#' if r.random() < density else '.' for _ in range(cols)) for _ in range(rows)]
        g[0] = '.' + g[0][1:]
        g[-1] = g[-1][:-1] + '.'
        if reachable(g):
            return g


def snake(rows, cols):
    # Open rows joined alternately at the right and left end: one long winding corridor.
    g = []
    for i in range(rows):
        if i % 2 == 0:
            g.append('.' * cols)
        else:
            g.append('#' * (cols - 1) + '.' if i % 4 == 1 else '.' + '#' * (cols - 1))
    return g


def cases(r):
    out = [fmt(['..###', '#....', '#.#.#', '#.#.#', '#.#..'])]
    out += [fmt(g) for g in (['.'], ['..'], ['.', '.'], ['.' * 40], ['.'] * 40, ['.#', '..'], ['..', '#.'],
                             ['...', '##.', '...', '.##', '...'], ['.#...', '.#.#.', '...#.'],
                             ['.....', '.###.', '...#.', '##.#.', '...#.'])]
    out.append(fmt(['.' * 40] * 40))
    out.append(fmt(snake(39, 40)))
    out.append(fmt(snake(37, 40) + ['#' * 39 + '.'] * 3))
    out.append(fmt([''.join(col) for col in zip(*snake(39, 40))] ))
    for rows, cols, density in [(5, 5, 0.3), (8, 12, 0.3), (12, 8, 0.35), (20, 20, 0.3), (40, 40, 0.1), (40, 40, 0.25),
                                (40, 40, 0.33), (40, 40, 0.36), (40, 3, 0.3), (3, 40, 0.3), (2, 40, 0.2)]:
        out.append(fmt(scatter(r, rows, cols, density)))
    return out
