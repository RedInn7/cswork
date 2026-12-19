LEVEL = '中等'
TAGS = ['搜索', '连通块', '网格']
SAMPLES = 1
MAX_N = (50, 50, 20)

FOUR = ((1, 0), (-1, 0), (0, 1), (0, -1))
EIGHT = FOUR + ((1, 1), (1, -1), (-1, 1), (-1, -1))


def read(s):
    lines, photos, k = s.split('\n'), [], 0
    while True:
        w, h = map(int, lines[k].split())
        if w == 0 and h == 0:
            return photos
        photos.append(lines[k + 1:k + 1 + h])
        k += h + 1


def size(s):
    photos = read(s)
    return max(len(g[0]) for g in photos), max(len(g) for g in photos), len(photos)


def blocks(grid, inside, moves):
    # Connected blocks of the cells for which inside(char) holds.
    h, w = len(grid), len(grid[0])
    seen = [[False] * w for _ in range(h)]
    for y in range(h):
        for x in range(w):
            if seen[y][x] or not inside(grid[y][x]):
                continue
            seen[y][x] = True
            stack, block = [(y, x)], []
            while stack:
                cy, cx = stack.pop()
                block.append((cy, cx))
                for dy, dx in moves:
                    ny, nx = cy + dy, cx + dx
                    if 0 <= ny < h and 0 <= nx < w and not seen[ny][nx] and inside(grid[ny][nx]):
                        seen[ny][nx] = True
                        stack.append((ny, nx))
            yield block


def dice(grid, moves=FOUR, count=None):
    h, w = len(grid), len(grid[0])
    owner = [[-1] * w for _ in range(h)]
    total = 0
    for k, block in enumerate(blocks(grid, lambda c: c != '.', moves)):
        total = k + 1
        for y, x in block:
            owner[y][x] = k
    dots = [0] * total
    for block in blocks(grid, lambda c: c == 'X', moves):
        dots[owner[block[0][0]][block[0][1]]] += len(block) if count == 'pixels' else 1
    return dots


def report(s, order=sorted, **how):
    out = []
    for k, grid in enumerate(read(s)):
        out.append(f'Throw {k + 1}\n{" ".join(map(str, order(dice(grid, **how))))}\n')
    return '\n'.join(out)


def solve(s):
    return report(s)


def wrong_diagonal(s):
    # Lets pixels that only touch at a corner count as connected.
    return report(s, moves=EIGHT)


def wrong_count_pixels(s):
    # Counts X pixels instead of blocks of X pixels.
    return report(s, count='pixels')


def wrong_unsorted(s):
    # Prints the dice in the order they are found.
    return report(s, order=list)


def repair(grid, r):
    # Make every die show 1 to 6 dots, changing as little as possible.
    while True:
        h, w = len(grid), len(grid[0])
        owner = {}
        die = list(blocks(grid, lambda c: c != '.', FOUR))
        for k, block in enumerate(die):
            for cell in block:
                owner[cell] = k
        dots = [[] for _ in die]
        for block in blocks(grid, lambda c: c == 'X', FOUR):
            dots[owner[block[0]]].append(block)
        fine = True
        for block, found in zip(die, dots):
            if not found:
                y, x = r.choice(block)
                grid[y][x] = 'X'
                fine = False
            for extra in found[6:]:
                for y, x in extra:
                    grid[y][x] = '*'
        if fine:
            return [''.join(row) for row in grid]
        grid = [list(row) for row in grid]


def scatter(r, w, h, rects, dot, bare=0.0):
    grid = [['.'] * w for _ in range(h)]
    for _ in range(rects):
        rw, rh = r.randint(1, max(1, w // 4)), r.randint(1, max(1, h // 4))
        x0, y0 = r.randint(0, w - rw), r.randint(0, h - rh)
        for y in range(y0, y0 + rh):
            for x in range(x0, x0 + rw):
                if r.random() >= bare:
                    grid[y][x] = 'X' if r.random() < dot else '*'
    if all(c == '.' for row in grid for c in row):
        grid[r.randrange(h)][r.randrange(w)] = '*'
    return repair(grid, r)


def fmt(photos):
    return ''.join(f'{len(g[0])} {len(g)}\n' + '\n'.join(g) + '\n' for g in photos) + '0 0\n'


SAMPLE = '''..............................
..............................
...............*..............
...*****......****............
...*X***.....**X***...........
...*****....***X**............
...***X*.....****.............
...*****.......*..............
..............................
........***........******.....
.......**X****.....*X**X*.....
......*******......******.....
.....****X**.......*X**X*.....
........***........******.....
..............................'''.split('\n')


def cases(r):
    out = [fmt([SAMPLE])]
    corner = ['X.X.X', '.X.X.', 'X.X.X', '.....', '*X*X*']
    stairs = ['X*...', '*X...', '..XX.', '..XX.', '....X']
    lone = ['.....', '..X..', '.....', '.....', '.....']
    ring = ['XXXXX', 'X***X', 'X*X*X', 'X***X', 'XXXXX']
    out.append(fmt([corner, stairs, lone, ring]))
    out.append(fmt([['*' * 50] * 49 + ['*' * 49 + 'X']]))
    snake = [('*' * 50 if y % 4 == 0 else ('.' * 49 + '*' if y % 4 == 1 else ('*' * 50 if y % 4 == 2 else '*' + '.' * 49))) for y in range(50)]
    snake[0] = 'X*X*X*' + '*' * 44
    snake[49] = '.' * 50
    out.append(fmt([repair([list(row) for row in snake], r)]))
    out.append(fmt([scatter(r, r.randint(5, 9), r.randint(5, 9), r.randint(1, 5), 0.3) for _ in range(20)]))
    out.append(fmt([scatter(r, r.randint(5, 20), r.randint(5, 20), r.randint(3, 12), 0.4, 0.2) for _ in range(20)]))
    out.append(fmt([scatter(r, 50, 50, 25, 0.1), scatter(r, 5, 50, 6, 0.3), scatter(r, 50, 5, 6, 0.3)]))
    out.append(fmt([scatter(r, 50, 50, 60, 0.05, 0.1) for _ in range(20)]))
    out.append(fmt([scatter(r, 50, 50, 40, 0.5, 0.3) for _ in range(20)]))
    out.append(fmt([scatter(r, r.randint(30, 50), r.randint(30, 50), r.randint(10, 80), r.random() * 0.3, r.random() * 0.4) for _ in range(20)]))
    return out
