LEVEL = '中等'
TAGS = ['广度优先搜索', '状态搜索', '字符串']
SAMPLES = 1
MAX_N = (1000, 10)


def boards(s):
    t = s.split()
    out = []
    for i in range(0, len(t), 2):
        if t[i] == '0':
            break
        out.append(t[i + 1])
    return out


def size(s):
    b = boards(s)
    return len(b), max(map(len, b))


def swap(b, i, j):
    i, j = min(i, j), max(i, j)
    return b[:i] + b[j] + b[i + 1:j] + b[i] + b[j + 1:]


def moves(b, step=False, single=False, left=True):
    n = len(b)
    out = []
    a = b.index('A')
    for d in ((1, -1) if left else (1,)):
        j = a + d
        if 0 <= j < n and b[j] == 'B':
            while 0 <= j < n and b[j] == 'B':
                j += d
            if 0 <= j < n and (not single or abs(j - a) == 2):
                out.append(swap(b, a, j))
        elif step and 0 <= j < n:
            out.append(swap(b, a, j))
    for i in range(n):
        if b[i] == 'B':
            for j in (i - 1, i + 1):
                if 0 <= j < n and b[j] == '.':
                    out.append(swap(b, i, j))
    return out


def reach(b, **rules):
    seen = {b}
    todo = [b]
    while todo:
        cur = todo.pop()
        if cur[-1] == 'A':
            return 'Y'
        for nxt in moves(cur, **rules):
            if nxt not in seen:
                seen.add(nxt)
                todo.append(nxt)
    return 'N'


def run(s, **rules):
    memo = {}
    out = []
    for b in boards(s):
        if b not in memo:
            memo[b] = reach(b, **rules)
        out.append(memo[b])
    return '\n'.join(out)


def solve(s):
    return run(s)


def wrong_king_steps(s):
    # Lets the king walk onto a neighbouring empty pad.
    return run(s, step=True)


def wrong_single_hop(s):
    # Only lets the king jump over exactly one small frog.
    return run(s, single=True)


def wrong_no_left(s):
    # Never lets the king jump to the left.
    return run(s, left=False)


def wrong_count_only(s):
    # Answers from the counts alone (two small frogs and an empty pad), missing the 3-pad rows where one frog is enough.
    return '\n'.join('Y' if b.count('B') >= 2 and '.' in b else 'N' for b in boards(s))


def fmt(bs):
    return ''.join(f'{len(b)}\n{b}\n' for b in bs) + '0\n'


def cases(r):
    def every(n):
        return ['A' + ''.join('B' if mask >> k & 1 else '.' for k in range(n - 1)) for mask in range(1 << (n - 1))]

    out = [fmt(['A.B..B', 'A.B...', 'ABBBBB', 'A.'])]
    out.append(fmt(['A.', 'AB']))
    out.append(fmt(['ABBBBBBBB.']))
    out.append(fmt([b for n in range(2, 7) for b in every(n)]))
    out.append(fmt(every(7) + every(8)))
    out.append(fmt(every(9)))
    ten = every(10)
    out.append(fmt(ten[:256]))
    out.append(fmt(ten[256:]))
    out.append(fmt([r.choice(every(r.randint(2, 10))) for _ in range(1000)]))
    return out
