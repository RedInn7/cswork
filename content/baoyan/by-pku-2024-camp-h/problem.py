LEVEL = '困难'
TAGS = ['搜索', '迭代加深', '剪枝']
SAMPLES = 1
MAX_N = (5, 5)


def grids(s):
    rows = [list(map(int, line.split())) for line in s.split('\n') if line.strip()]
    out = []
    for k in range(rows[0][0]):
        gone = 0
        for x in rows[2 + 2 * k][1:]:
            gone |= 1 << x - 1
        out.append((rows[1 + 2 * k][0], gone))
    return out


def size(s):
    data = grids(s)
    return len(data), max(n for n, _ in data)


def squares(n, sizes=None):
    # Every square as a bitmask of its boundary sticks; stick x is bit x - 1.
    w = 2 * n + 1
    out = []
    for side in sizes or range(1, n + 1):
        for r in range(n - side + 1):
            for c in range(n - side + 1):
                mask = 0
                for d in range(side):
                    for x in (r * w + c + d, (r + side) * w + c + d, (r + d) * w + n + c, (r + d) * w + n + c + side):
                        mask |= 1 << x
                out.append(mask)
    return out


def least(n, gone, sizes=None):
    sq = [m for m in squares(n, sizes) if not m & gone]
    if not sq:
        return 0
    sticks = [[1 << b for b in range(2 * n * (n + 1)) if m >> b & 1] for m in sq]
    dead = set()

    def lower(taken):
        # Squares that share no stick each need a stick of their own.
        used = count = 0
        for m in sq:
            if not m & taken and not m & used:
                used |= m
                count += 1
        return count

    def search(taken, left):
        if (taken, left) in dead:
            return False
        dead.add((taken, left))
        if lower(taken) > left:
            return False
        for k, m in enumerate(sq):
            if not m & taken:
                break
        else:
            return True
        return any(search(taken | b, left - 1) for b in sticks[k])

    depth = lower(0)
    while not search(0, depth):
        depth += 1
    return depth


def solve(s):
    return '\n'.join(str(least(n, gone)) for n, gone in grids(s))


def wrong_busiest_stick(s):
    # Greedy: keeps removing the stick that lies on the most surviving squares.
    def greedy(n, gone):
        sq = [m for m in squares(n) if not m & gone]
        count = 0
        while sq:
            best = max(range(2 * n * (n + 1)), key=lambda b: sum(m >> b & 1 for m in sq))
            sq = [m for m in sq if not m >> best & 1]
            count += 1
        return count

    return '\n'.join(str(greedy(n, gone)) for n, gone in grids(s))


def wrong_unit_squares(s):
    # Destroys the 1 x 1 squares only, assuming the larger ones fall with them.
    return '\n'.join(str(least(n, gone, [1])) for n, gone in grids(s))


def fmt(data):
    out = [str(len(data))]
    for n, gone in data:
        ids = [b + 1 for b in range(2 * n * (n + 1)) if gone >> b & 1]
        out += [str(n), ' '.join(map(str, [len(ids)] + ids))]
    return '\n'.join(out) + '\n'


def pick(r, n, k):
    return n, sum(1 << b for b in r.sample(range(2 * n * (n + 1)), k))


def cases(r):
    out = [fmt([(2, 0), (3, 1 << 11 | 1 << 16 | 1 << 22)])]
    out.append(fmt([(1, 0)]))
    out.append(fmt([(1, 1), (2, 1 << 12 - 1), (2, 0b111111111111), (3, 0), (4, 0)]))
    out.append(fmt([pick(r, 2, r.randint(0, 5)) for _ in range(5)]))
    out.append(fmt([pick(r, 3, r.randint(0, 10)) for _ in range(5)]))
    out.append(fmt([pick(r, 4, r.randint(0, 12)) for _ in range(5)]))
    out.append(fmt([pick(r, 4, k) for k in (1, 2, 3, 20, 30)]))
    out.append(fmt([pick(r, 5, k) for k in (5, 10, 20, 40, 59)]))
    out.append(fmt([(5, 0), pick(r, 5, 1), pick(r, 5, 2), pick(r, 5, 3), pick(r, 5, 4)]))
    out.append(fmt([(5, 0), (5, (1 << 60) - 1), pick(r, 5, 2), pick(r, 5, 2), pick(r, 5, 6)]))
    return out
