LEVEL = '简单'
TAGS = ['矩阵', '模拟']
SAMPLES = 1
MAX_N = 100


def grid(s):
    n, *v = map(int, s.split())
    return n, [v[i * n:(i + 1) * n] for i in range(n)]


def solve(s):
    n, g = grid(s)
    area = edge = 0
    for i in range(n):
        for j in range(n):
            if g[i][j] > 50:
                continue
            area += 1
            for x, y in ((i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)):
                if not (0 <= x < n and 0 <= y < n) or g[x][y] > 50:
                    edge += 1
                    break
    return f'{area} {edge}'


def wrong_strict(s):
    # Uses < 50, so a pixel of exactly 50 is not counted.
    n, g = grid(s)
    area = edge = 0
    for i in range(n):
        for j in range(n):
            if g[i][j] >= 50:
                continue
            area += 1
            for x, y in ((i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)):
                if not (0 <= x < n and 0 <= y < n) or g[x][y] >= 50:
                    edge += 1
                    break
    return f'{area} {edge}'


def wrong_image_border(s):
    # Skips neighbours outside the image, so pixels on the image border are not edge pixels.
    n, g = grid(s)
    area = edge = 0
    for i in range(n):
        for j in range(n):
            if g[i][j] > 50:
                continue
            area += 1
            for x, y in ((i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)):
                if 0 <= x < n and 0 <= y < n and g[x][y] > 50:
                    edge += 1
                    break
    return f'{area} {edge}'


def wrong_count_sides(s):
    # Counts every exposed side, so a pixel with two exposed sides is counted twice.
    n, g = grid(s)
    area = edge = 0
    for i in range(n):
        for j in range(n):
            if g[i][j] > 50:
                continue
            area += 1
            for x, y in ((i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)):
                if not (0 <= x < n and 0 <= y < n) or g[x][y] > 50:
                    edge += 1
    return f'{area} {edge}'


def fmt(g):
    return f'{len(g)}\n' + ''.join(' '.join(map(str, row)) + '\n' for row in g)


def cases(r):
    sample = [[99, 99, 99, 99, 99, 99], [99, 99, 99, 50, 99, 99], [99, 99, 49, 49, 50, 51],
              [99, 50, 20, 25, 52, 99], [40, 50, 99, 99, 99, 99], [99, 99, 99, 99, 99, 99]]

    def blob(n, cells, low=(0, 50), high=(51, 255)):
        # A connected tumour grown from a random pixel.
        start = (r.randrange(n), r.randrange(n))
        inside, edge = {start}, [start]
        while len(inside) < cells:
            i, j = r.choice(edge)
            x, y = r.choice(((i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)))
            if 0 <= x < n and 0 <= y < n and (x, y) not in inside:
                inside.add((x, y))
                edge.append((x, y))
        return [[r.randint(*low) if (i, j) in inside else r.randint(*high) for j in range(n)] for i in range(n)]

    out = [fmt(sample), fmt([[50]]), fmt([[0]]), fmt([[50, 51], [51, 51]]), fmt([[0, 50], [50, 0]])]
    out.append(fmt([[50] * 3 for _ in range(3)]))
    out.append(fmt([[255] * 5, [255, 50, 50, 50, 255], [255, 50, 50, 50, 255], [255, 50, 50, 50, 255], [255] * 5]))
    out.append(fmt([[51, 50, 51], [50, 50, 50], [51, 50, 51]]))
    for n, cells in [(4, 5), (7, 20), (10, 40), (20, 150), (50, 1200)]:
        out.append(fmt(blob(n, cells, (49, 50), (51, 52))))
    out.append(fmt(blob(100, 1)))
    out.append(fmt(blob(100, 4000)))
    out.append(fmt(blob(100, 9000, (50, 50), (51, 51))))
    out.append(fmt([[r.randint(0, 50) for _ in range(100)] for _ in range(100)]))
    return out
