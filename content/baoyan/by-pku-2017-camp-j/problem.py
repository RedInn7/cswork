LEVEL = '困难'
TAGS = ['状态压缩', '动态规划', '搜索']
SAMPLES = 1
MAX_N = (10, 15, 15)


def read(s):
    rows = s.split()
    maps, k = [], 0
    while rows[k] != '0' or rows[k + 1] != '0':
        h = int(rows[k])
        maps.append(rows[k + 2:k + 2 + h])
        k += 2 + h
    return maps


def size(s):
    maps = read(s)
    return len(maps), max(map(len, maps)), max(len(g[0]) for g in maps)


def kinds(g, own=True, under_digits=True):
    # Groups the island sections by the set of digits (a bitmask) whose 3x3 area holds them.
    h, w = len(g), len(g[0])
    digits = [(a, b) for a in range(h) for b in range(w) if g[a][b].isdigit()]
    index = {p: k for k, p in enumerate(digits)}
    count = {}
    for a in range(h):
        for b in range(w):
            if g[a][b] == '.' or not under_digits and g[a][b].isdigit():
                continue
            sig = 0
            for x in (a - 1, a, a + 1):
                for y in (b - 1, b, b + 1):
                    if (x, y) in index and (own or (x, y) != (a, b)):
                        sig |= 1 << index[x, y]
            if sig:
                count[sig] = count.get(sig, 0) + 1
    return [int(g[a][b]) for a, b in digits], count


def fewest(g, own=True, under_digits=True):
    need, count = kinds(g, own, under_digits)
    n = len(need)
    # Order: keep finishing the digit that leaves the fewest digits half covered.
    left, groups, opened = set(count), [], 0
    while left:
        best = None
        for k in range(n):
            mine = [s for s in left if s >> k & 1]
            if mine:
                touched, rest = opened, 0
                for s in left:
                    if s >> k & 1:
                        touched |= s
                    else:
                        rest |= s
                key = (bin(touched & rest).count('1'), len(mine), k)
                if best is None or key < best[0]:
                    best = (key, mine, touched & rest)
        left -= set(best[1])
        opened = best[2]
        # Digits outside "opened" that this group touched are finished after it.
        groups.append((sorted(best[1]), opened))
    # A state packs what every digit still lacks into 5 bits each; the fifth bit catches borrows.
    guard = sum(16 << 5 * k for k in range(n))
    cur = {sum(v << 5 * k for k, v in enumerate(need)): 0}
    seen = 0
    for group, opened in groups:
        for s in group:
            seen |= s
            delta = sum(1 << 5 * k for k in range(n) if s >> k & 1)
            check = delta << 4
            nxt = {}
            for state, used in cur.items():
                for _ in range(count[s] + 1):
                    if nxt.get(state, 999) > used:
                        nxt[state] = used
                    state = (state | guard) - delta
                    if state & check != check:
                        break
                    state &= ~guard
                    used += 1
            cur = nxt
        closed = sum(15 << 5 * k for k in range(n) if seen >> k & 1 and not opened >> k & 1)
        cur = {state: used for state, used in cur.items() if not state & closed}
    return cur.get(0, -1)


def answer(s, **how):
    return '\n'.join(str(fewest(g, **how)) for g in read(s))


def solve(s):
    return answer(s)


def wrong_eight_neighbours(s):
    # Counts only the 8 surrounding sections for a digit, not the digit's own section.
    return answer(s, own=False)


def wrong_no_chest_under_digit(s):
    # Assumes a section showing a digit cannot hold a chest itself.
    return answer(s, under_digits=False)


def wrong_greedy(s):
    # Keeps burying a chest where it serves the most unfinished digits.
    out = []
    for g in read(s):
        need, count = kinds(g)
        used = 0
        while any(need):
            fits = [sig for sig in count if count[sig] and all(need[k] for k in range(len(need)) if sig >> k & 1)]
            if not fits:
                break
            sig = max(fits, key=lambda v: (bin(v).count('1'), v))
            count[sig] -= 1
            used += 1
            for k in range(len(need)):
                if sig >> k & 1:
                    need[k] -= 1
        out.append(used)
    return '\n'.join(map(str, out))


def fmt(maps):
    return ''.join(f'{len(g)} {len(g[0])}\n' + ''.join(row + '\n' for row in g) for g in maps) + '0 0\n'


def chart(r, h, w, spots, sea=0.0, chests=0.4):
    # Buries chests first and writes the true counts on the chosen sections, so the map is consistent.
    g = [['.' if r.random() < sea else '*' for _ in range(w)] for _ in range(h)]
    if isinstance(spots, int):
        land = [(a, b) for a in range(h) for b in range(w) if g[a][b] == '*']
        if not land:
            g[0][0] = '*'
            land = [(0, 0)]
        spots = r.sample(land, min(spots, len(land)))
    for a, b in spots:
        g[a][b] = '*'
    buried = {(a, b) for a in range(h) for b in range(w) if g[a][b] == '*' and r.random() < chests}
    for a, b in spots:
        g[a][b] = str(sum((x, y) in buried for x in (a - 1, a, a + 1) for y in (b - 1, b, b + 1)))
    return [''.join(row) for row in g]


SHAPES = [
    [(7, b) for b in range(15)],
    [(a, 7) for a in range(15)],
    [(a, a) for a in range(15)],
    [(7, b) for b in range(8)] + [(8, b) for b in range(7)],
    [(a, b) for a in range(6, 9) for b in range(5, 10)],
    [(a, b) for a in range(5, 9) for b in range(5, 9)][:15],
    [(7, b) for b in range(3, 11)] + [(a, 7) for a in range(3, 11) if a != 7],
    [(3, b) for b in range(3, 11)] + [(a, 3) for a in range(4, 11)],
    [(1 + 2 * a, 1 + 2 * b) for a in range(4) for b in range(4)][:15],
    [(1 + 3 * a, 1 + 3 * b) for a in range(4) for b in range(4)][:15],
    [(4, b) for b in range(4, 9)] + [(8, b) for b in range(4, 9)] + [(5, 4), (6, 4), (7, 4), (5, 8), (6, 8)],
    [(7 + b % 2, b) for b in range(15)],
]


def cases(r):
    out = [fmt([['*2.2**', '..*...', '..2...', '..*...', '*2.2**'], ['.*2*.', '..*..', '..*..', '..2..', '..*..', '.*2*.'],
                ['.1111.', '**...*', '33....', '**...0', '.*2**.'], ['....1....', '...1.1...', '....1....', '.1..*..1.', '1.1***1.1', '.1..*..1.'],
                ['*********', '*4*4*4*4*', '*********', '*4*4*4*4*', '*********', '*4*4*4*4*', '*********', '*4*4*4***', '*********']])]
    out.append(fmt([['0']]))
    out.append(fmt([['1'], ['*1*'], ['1.', '.*'], ['4*', '**'], ['***', '*9*', '***'], ['11'], ['1*1'], ['1**1'], ['*0*', '***', '*1*']]))
    out.append(fmt([['121'], ['2.', '.2'], ['1*', '*1', '1*'], ['*1*1*', '..2..'], ['12321'], ['2*2', '***', '2*2'], ['33', '33'],
                    ['1*1*1', '*****', '1*1*1'], ['*3*', '3*3', '*3*'], ['1221']]))
    out.append(fmt([chart(r, r.randint(1, 5), r.randint(1, 5), r.randint(1, 5), r.choice([0, 0.2, 0.4]), r.choice([0.2, 0.5, 0.8])) for _ in range(10)]))
    out.append(fmt([chart(r, r.randint(4, 9), r.randint(4, 9), r.randint(6, 15), r.choice([0, 0.15]), r.choice([0.3, 0.5, 0.7])) for _ in range(10)]))
    out.append(fmt([chart(r, 15, 15, shape, r.choice([0, 0, 0.1]), r.choice([0.2, 0.4, 0.5, 0.6, 0.8])) for shape in SHAPES[:10]]))
    out.append(fmt([chart(r, 15, 15, shape, 0, 0.5) for shape in SHAPES[10:]] + [chart(r, 15, 15, 15, sea, 0.5) for sea in (0, 0, 0, 0.1, 0.2, 0.3, 0.5, 0.05)]))
    dense = [chart(r, 15, 15, r.sample([(a + x, b + y) for x in range(5) for y in range(5)], 15), 0, 0.6) for a, b in [(0, 0), (10, 10), (5, 5), (0, 9), (3, 7)]]
    out.append(fmt(dense + [chart(r, 15, 15, 15, 0, c) for c in (0, 1, 0.9, 0.1, 0.5)]))
    return out
