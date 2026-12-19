LEVEL = '困难'
TAGS = ['模拟', '计算几何', '并查集']
SAMPLES = 1
MAX_N = (20, 20, 249)

KNIGHT = ((1, 2), (2, 1), (2, -1), (1, -2), (-1, -2), (-2, -1), (-2, 1), (-1, 2))


def datasets(s):
    t = list(map(int, s.split()))
    out, at = [], 0
    while t[at]:
        n, m = t[at], t[at + 1]
        at += 2
        out.append((n, [(t[at + 2 * k], t[at + 2 * k + 1]) for k in range(m)]))
        at += 2 * m
    return out


def size(s):
    d = datasets(s)
    return len(d), max(n for n, _ in d), max(len(moves) for _, moves in d)


def side(a, b, c):
    v = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    return (v > 0) - (v < 0)


def crosses(a, b, c, d):
    # Knight-move segments have no grid point inside them, so two of them either
    # share an endpoint or cross properly.
    return side(a, b, c) * side(a, b, d) < 0 and side(c, d, a) * side(c, d, b) < 0


class Board:
    def __init__(self, n, block='all'):
        self.n = n
        self.block = block
        self.colour = {}
        self.links = {}

    def blocked(self, a, b, colour):
        if self.block == 'none':
            return False
        for x in range(min(a[0], b[0]) - 2, max(a[0], b[0]) + 3):
            for y in range(min(a[1], b[1]) - 2, max(a[1], b[1]) + 3):
                c = (x, y)
                for d in self.links.get(c, ()):
                    if self.block == 'other' and self.colour[c] == colour:
                        continue
                    if self.block == 'touch':
                        if len({a, b, c, d}) < 4:
                            return True
                    if crosses(a, b, c, d):
                        return True
        return False

    def partners(self, p, colour):
        out = []
        for dx, dy in KNIGHT:
            q = (p[0] + dx, p[1] + dy)
            if self.colour.get(q) == colour and not self.blocked(p, q, colour):
                out.append(q)
        return out

    def wins(self, p, colour, partners):
        # Does the group that p joins reach both of this colour's end zones?
        axis = colour
        seen = {p} | set(partners)
        todo = list(partners)
        while todo:
            for q in self.links.get(todo.pop(), ()):
                if q not in seen:
                    seen.add(q)
                    todo.append(q)
        ends = {q[axis] for q in seen}
        return 0 in ends and self.n in ends

    def place(self, p, colour, partners):
        self.colour[p] = colour
        self.links[p] = list(partners)
        for q in partners:
            self.links[q].append(p)


def judge(n, moves, block='all'):
    board = Board(n, block)
    won = False
    for k, p in enumerate(moves):
        colour = k % 2
        partners = board.partners(p, colour)
        won = board.wins(p, colour, partners)
        board.place(p, colour, partners)
    return 'yes' if won else 'no'


def solve(s):
    return '\n'.join(judge(n, moves) for n, moves in datasets(s))


def wrong_no_crossing(s):
    # Links every knight-move pair of the same colour without checking for crossings.
    return '\n'.join(judge(n, moves, 'none') for n, moves in datasets(s))


def wrong_other_colour_only(s):
    # Only lets the opponent's segments block a new one; a player's own segments can block too.
    return '\n'.join(judge(n, moves, 'other') for n, moves in datasets(s))


def wrong_endpoint_touch(s):
    # Treats a shared endpoint as touching, so a peg can never carry two segments.
    return '\n'.join(judge(n, moves, 'touch') for n, moves in datasets(s))


def fmt(games, r=None):
    rows = []
    for n, moves in games:
        rows.append(f'{n} {len(moves)}')
        at = 0
        while at < len(moves):
            k = r.randint(1, 8) if r else 6
            rows.append(' '.join(f'{x} {y}' for x, y in moves[at:at + k]))
            at += k
    return '\n'.join(rows) + '\n0 0\n'


def allowed(n, p, colour):
    # Black (0) keeps off y = 0 and y = n, White (1) keeps off x = 0 and x = n.
    return 0 <= p[0] <= n and 0 <= p[1] <= n and 0 < p[1 - colour] < n


def game(r, n, m, want, bias):
    # A legal game of m moves with no win before the last move; None if the wanted ending is out of reach.
    board = Board(n)
    moves = []
    free = [(x, y) for x in range(n + 1) for y in range(n + 1)]
    mine = ([], [])
    for k in range(m):
        colour = k % 2
        spots = [p for p in free if allowed(n, p, colour)]
        last = k == m - 1
        if last and want:
            spots = [p for p in spots if board.wins(p, colour, board.partners(p, colour))]
            if not spots:
                return None
            p = r.choice(spots)
        else:
            near = [q for q in ((a[0] + dx, a[1] + dy) for a in mine[colour][-6:] for dx, dy in KNIGHT)
                    if allowed(n, q, colour) and q not in board.colour]
            p = None
            for _ in range(60):
                q = r.choice(near) if near and r.random() < bias else r.choice(spots)
                if not board.wins(q, colour, board.partners(q, colour)):
                    p = q
                    break
            if p is None:
                return None
        board.place(p, colour, board.partners(p, colour))
        mine[colour].append(p)
        free.remove(p)
        moves.append(p)
    return n, moves


def cases(r):
    def make(n, m, want, bias):
        # A win in m moves may be impossible on a wide board: settle for a loss after enough tries.
        m = min(m, (n + 1) * (n + 1) * 3 // 10 * 2 - 1)
        tries = 0
        while True:
            tries += 1
            g = game(r, n, m, want and tries <= 300, bias)
            if g:
                return g

    out = [fmt([
        (4, [(0, 2), (2, 4), (4, 2), (3, 2), (2, 3)]),
        (4, [(0, 2), (2, 4), (4, 2), (3, 2), (2, 1)]),
        (7, [(0, 3), (6, 5), (3, 2), (5, 7), (7, 2), (4, 4), (5, 3), (5, 2), (4, 5), (4, 0), (2, 4)]),
    ])]
    # The last peg would join both sides, but a white segment cuts one of its links; then the same game without that segment.
    out.append(fmt([
        (4, [(0, 2), (1, 3), (4, 2), (2, 1), (2, 3)]),
        (4, [(0, 2), (1, 3), (4, 2), (3, 3), (2, 3)]),
    ]))
    out.append(fmt([make(4, 5, w, 0.9) for w in (True, False, True, False)], r))
    out.append(fmt([make(r.randint(4, 6), r.choice((5, 7, 9, 11, 13)), r.random() < 0.5, 0.9) for _ in range(20)], r))
    out.append(fmt([make(r.randint(5, 9), r.choice((15, 21, 27, 33)), r.random() < 0.5, 0.85) for _ in range(20)], r))
    out.append(fmt([make(r.randint(8, 14), r.choice((41, 55, 77, 99)), r.random() < 0.5, 0.8) for _ in range(20)], r))
    out.append(fmt([make(r.randint(15, 20), r.choice((99, 149, 199, 249)), r.random() < 0.5, 0.8) for _ in range(20)], r))
    out.append(fmt([make(20, 249, k % 2 == 0, 0.7) for k in range(20)], r))
    return out
