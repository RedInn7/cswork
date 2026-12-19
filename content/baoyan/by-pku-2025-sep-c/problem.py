LEVEL = '中等'
TAGS = ['栈', '表达式求值', '字符串']
SAMPLES = 1
MAX_N = (10, 1000)


def lines(s):
    return [line for line in s.split('\n') if line.strip()]


def size(s):
    rows = lines(s)
    return len(rows), sum(map(len, rows))


def evaluate(expr, prec):
    vals, ops = [], []

    def apply():
        op = ops.pop()
        if op == '!':
            vals.append(not vals.pop())
        else:
            b, a = vals.pop(), vals.pop()
            vals.append((a and b) if op == '&' else (a or b))

    for ch in expr:
        if ch in 'VF':
            vals.append(ch == 'V')
        elif ch in '(!':
            ops.append(ch)
        elif ch == ')':
            while ops[-1] != '(':
                apply()
            ops.pop()
        elif ch in '&|':
            while ops and ops[-1] != '(' and prec[ops[-1]] >= prec[ch]:
                apply()
            ops.append(ch)
    while ops:
        apply()
    return 'V' if vals[0] else 'F'


def run(s, prec):
    return '\n'.join(evaluate(line, prec) for line in lines(s))


def solve(s):
    return run(s, {'|': 1, '&': 2, '!': 3})


def wrong_same_priority(s):
    # Treats & and | as equal and works left to right.
    return run(s, {'|': 1, '&': 1, '!': 3})


def wrong_not_binds_loosely(s):
    # Lets ! negate everything up to the next closing bracket instead of one operand.
    return run(s, {'|': 1, '&': 2, '!': 0})


def cases(r):
    def gen(depth):
        k = r.random()
        if depth == 0 or k < 0.25:
            return r.choice('VF')
        if k < 0.45:
            return '!' + gen(depth - 1)
        if k < 0.6:
            return '(' + gen(depth - 1) + ')'
        return gen(depth - 1) + r.choice('&|') + gen(depth - 1)

    def spaced(e, limit=None):
        out = []
        for ch in e:
            out.append(ch + ' ' * r.choice((0, 0, 1, 1, 2)))
        text = ''.join(out).rstrip()
        return text if limit is None or len(text) <= limit else e

    def expr(lo, hi):
        while True:
            e = gen(r.randint(3, 9))
            if lo <= len(e) <= hi:
                return e

    out = ['( V | V ) & F & ( F| V)\n!V | V & V & !F & (F | V ) & (!F | F | !V & V)\n(F&F|V|!V&!F&!(F|F&V))\n']
    out.append('V\n')
    out.append('F\n!F\n!!F\n!!!V\n( V )\n((F))\n')
    out.append('V|F&F\nF&F|V\nV|V&F\nF&V|V&F\n!V&F\n!F|V\n!(V&F)\n!V|!F&F\n')
    out.append('V | F & !V | F\n! ( V | F ) & V\n!!( F ) | !( !V & ( F | V ) )\n')
    for _ in range(4):
        out.append('\n'.join(spaced(expr(1, 60)) for _ in range(r.randint(1, 10))) + '\n')
    # Ten lines, 1000 characters in total.
    for _ in range(2):
        rows = [expr(40, 100) for _ in range(10)]
        for k in range(10):
            rows[k] = spaced(rows[k], 100)
        k = 0
        while sum(map(len, rows)) < 1000:
            at = r.randrange(1, len(rows[k]))
            rows[k] = rows[k][:at] + ' ' + rows[k][at:]
            k = (k + 1) % 10
        out.append('\n'.join(rows) + '\n')
    # One long line: deep brackets, a long run of !, and a long flat chain.
    out.append('!' + '(' * 499 + 'V' + ')' * 499 + '\n')
    out.append('!' * 999 + 'F' + '\n')
    chain = '!V'
    while len(chain) < 1000:
        chain += r.choice('&|') + r.choice('VF')
    out.append(chain + '\n')
    return out
