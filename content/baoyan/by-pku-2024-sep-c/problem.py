from collections import deque

LEVEL = '简单'
TAGS = ['广度优先搜索', '最短路']
SAMPLES = 1
MAX_N = 1000


def bfs(maze, moves):
    n = len(maze)
    dist = {maze.index('S'): 0}
    queue = deque(dist)
    while queue:
        x = queue.popleft()
        if maze[x] == 'T':
            return dist[x]
        for y in moves(x, n):
            if 0 <= y < n and maze[y] != '#' and y not in dist:
                dist[y] = dist[x] + 1
                queue.append(y)
    return -1


def solve(s):
    return str(bfs(s.split()[1], lambda x, n: (x - 1, x + 1, n - x - 1)))


def wrong_mirror_n_minus_x(s):
    # Off by one in the mirror cell: n - x instead of n - x - 1.
    return str(bfs(s.split()[1], lambda x, n: (x - 1, x + 1, n - x)))


def wrong_one_teleport(s):
    # Compares walking directly with a single teleport from the start followed by walking.
    maze = s.split()[1]
    n, start = len(maze), maze.index('S')
    walk = lambda x, n: (x - 1, x + 1)
    best = bfs(maze, walk)
    if maze[n - start - 1] != '#':
        again = bfs(maze.replace('S', '.')[:n - start - 1] + 'S' + maze.replace('S', '.')[n - start:], walk)
        if maze[n - start - 1] == 'T':
            again = 0
        if again >= 0 and (best < 0 or again + 1 < best):
            best = again + 1
    return str(best)


def wrong_blocked_by_walls(s):
    # Refuses to teleport when a wall stands anywhere between the cell and its mirror.
    maze = s.split()[1]

    def moves(x, n):
        y = n - x - 1
        return (x - 1, x + 1) if '#' in maze[min(x, y):max(x, y) + 1] else (x - 1, x + 1, y)

    return str(bfs(maze, moves))


def fmt(maze):
    return f'{len(maze)}\n{maze}\n'


def rand(r, n, walls):
    cells = ['#' if r.random() < walls else '.' for _ in range(n)]
    a, b = r.sample(range(n), 2)
    cells[a], cells[b] = 'S', 'T'
    return fmt(''.join(cells))


def cases(r):
    out = [fmt('S#...#T#...')]
    out += [fmt(m) for m in ('ST', 'TS', 'S.T', 'S#T', 'S#.T', 'S#T.', '.S#T#', 'S..T', 'S.......T', '#S#.T', 'T#S#.', 'S##.#T#.#..',
                             '..S#....T..', 'S#.#.#.#T#.', '.#S#.T.#.', 'S#..#..T#.#..')]
    for n, walls in [(8, 0.3), (9, 0.4), (12, 0.3), (15, 0.5), (20, 0.3), (31, 0.2), (50, 0.15), (100, 0.1), (300, 0.05), (999, 0.02),
                     (1000, 0.01), (1000, 0.005), (1000, 0.03), (1000, 0)]:
        out.append(rand(r, n, walls))
    out.append(fmt('S' + '.' * 998 + 'T'))
    out.append(fmt('S' + '.' * 498 + 'T' + '.' * 500))
    out.append(fmt('S' + '.' * 300 + '#' + '.' * 396 + '#' + '.' * 200 + 'T' + '.' * 100))
    out.append(fmt('.' * 400 + 'S' + '#' + '.' * 99 + '#' + '.' * 300 + 'T' + '.' * 197))
    out.append(fmt('S' + '#' * 998 + 'T'))
    out.append(fmt('S' + '.' * 499 + '#' + '.' * 248 + 'T' + '.' * 250))
    return out
