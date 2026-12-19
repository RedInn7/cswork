import string

LEVEL = '简单'
TAGS = ['栈', '模拟']
SAMPLES = 1
MAX_N = (62, 50, 100)


def size(s):
    x, *qs = s.split('\n')[:-1]
    return len(x), len(qs), max(map(len, qs))


def valid(x, q):
    if len(q) != len(x):
        return False
    stack, i = [], 0
    for ch in q:
        while (not stack or stack[-1] != ch) and i < len(x):
            stack.append(x[i])
            i += 1
        if not stack or stack[-1] != ch:
            return False
        stack.pop()
    return True


def solve(s):
    x, *qs = s.split()
    return '\n'.join('YES' if valid(x, q) else 'NO' for q in qs)


def wrong_no_length(s):
    # Runs the simulation without checking that every character of x gets popped.
    x, *qs = s.split()
    out = []
    for q in qs:
        stack, i, ok = [], 0, True
        for ch in q:
            while (not stack or stack[-1] != ch) and i < len(x):
                stack.append(x[i])
                i += 1
            if not stack or stack[-1] != ch:
                ok = False
                break
            stack.pop()
        out.append('YES' if ok else 'NO')
    return '\n'.join(out)


def wrong_permutation(s):
    # Only checks that the line is a rearrangement of x.
    x, *qs = s.split()
    return '\n'.join('YES' if sorted(q) == sorted(x) else 'NO' for q in qs)


def wrong_first_last(s):
    # Believes the only forbidden shape is "last pushed comes out first but first pushed is not last".
    x, *qs = s.split()
    out = []
    for q in qs:
        ok = sorted(q) == sorted(x) and not (q[0] == x[-1] and q != x[::-1])
        out.append('YES' if ok else 'NO')
    return '\n'.join(out)


def pops(r, x, bias):
    stack, i, out = [], 0, []
    while len(out) < len(x):
        if stack and (i == len(x) or r.random() < bias):
            out.append(stack.pop())
        else:
            stack.append(x[i])
            i += 1
    return ''.join(out)


def cases(r):
    alpha = string.ascii_letters + string.digits
    out = ['abc\nabc\nbca\ncab\n']
    out.append('a\na\nb\naa\nA\n')
    out.append('abcd\ndcba\nabcd\nbadc\ncabd\nadbc\ndabc\nabc\nabcde\nabca\nabcc\nABCD\nbcda\ncdba\n')
    out.append('aA1\n1Aa\naA1\nA1a\n1aA\na1A\naa1\n')
    for n in (3, 4, 5, 6, 8, 12, 30):
        x = ''.join(r.sample(alpha, n))
        qs = []
        for _ in range(r.randint(8, 50)):
            t = r.random()
            if t < 0.45:
                q = pops(r, x, r.random())
            elif t < 0.75:
                q = ''.join(r.sample(x, n))
            elif t < 0.85:
                q = pops(r, x, 0.5)[:r.randint(1, n)]
            elif t < 0.95:
                q = list(pops(r, x, 0.5))
                q[r.randrange(n)] = r.choice(alpha)
                q = ''.join(q)
            else:
                q = pops(r, x, 0.5) + r.choice(x)
            qs.append(q)
        out.append('\n'.join([x] + qs) + '\n')
    x = ''.join(r.sample(alpha, 62))
    qs = [x, x[::-1], x[1:] + x[0], x[-1] + x[:-1], x[:61], (x + x)[:100], pops(r, x, 0.5)[:40]]
    while len(qs) < 50:
        q = list(pops(r, x, r.choice((0.2, 0.5, 0.8))))
        if r.random() < 0.5:
            i = r.randrange(61)
            q[i], q[i + 1] = q[i + 1], q[i]
        qs.append(''.join(q))
    out.append('\n'.join([x] + qs) + '\n')
    return out
