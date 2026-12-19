LEVEL = '中等'
TAGS = ['模拟', '字符串']
SAMPLES = 1
MAX_N = (20, 100)

STEP_CAP = 20000


def programs(s):
    lines = s.split('\n')
    pos, out = 1, []
    for _ in range(int(lines[0])):
        n = int(lines[pos])
        out.append([ln.split() for ln in lines[pos + 1:pos + 1 + n]])
        pos += n + 1
    return out


def size(s):
    p = programs(s)
    return len(p), max(map(len, p))


def run(prog, cap=None):
    """Error messages of one program; None if it breaks a guarantee within cap steps (generator only)."""
    val = {}      # declared variables
    fresh = {}    # variable -> no reference since its latest Dcl
    errors = []
    pc = steps = 0
    while True:
        steps += 1
        if cap and (steps > cap or not 0 <= pc < len(prog)):
            return None
        t = prog[pc]
        op = t[0].upper()
        if op == 'END' and len(t) == 1:
            return errors
        nxt = pc + 1
        if op == 'DCL' and len(t) == 2:
            x = t[1]
            if fresh.get(x):
                errors.append(f'{pc + 1} 1')
            else:
                val[x] = 0
            fresh[x] = True
        elif op == 'GOTO' and len(t) == 2:
            nxt = int(t[1]) - 1
        else:
            x = t[1] if op in ('GOTO', 'INC', 'DEC') and len(t) > 1 and t[1] != '=' else t[0]
            if x not in val:
                errors.append(f'{pc + 1} 2')
            else:
                fresh[x] = False
                if len(t) == 3 and t[1] == '=':
                    val[x] = int(t[2])
                elif op == 'GOTO':
                    if val[x] > 0:
                        nxt = int(t[2]) - 1
                else:
                    val[x] += 1 if op == 'INC' else -1
                    if cap and abs(val[x]) > 9999:
                        return None
        pc = nxt


def solve(s):
    out = []
    for k, prog in enumerate(programs(s), 1):
        out.append(str(k))
        out += run(prog)
    return '\n'.join(out)


def wrong_fold_case(s):
    # Lowercases whole lines to match keywords, which merges variables x and X.
    out = []
    for k, prog in enumerate(programs(s.lower()), 1):
        out.append(str(k))
        out += run(prog, STEP_CAP * 5)  # None (a TypeError here) when the merged variables loop forever
    return '\n'.join(out)


def wrong_nonzero(s):
    # The conditional goto jumps whenever the variable is nonzero, not only when it is positive.
    out = []
    for k, prog in enumerate(programs(s), 1):
        out.append(str(k))
        val, fresh, pc, steps = {}, {}, 0, 0
        while prog[pc][0].upper() != 'END' or len(prog[pc]) != 1:
            steps += 1
            if steps > STEP_CAP * 5:
                raise RuntimeError('loops forever')
            t = prog[pc]
            op = t[0].upper()
            nxt = pc + 1
            if op == 'DCL' and len(t) == 2:
                if fresh.get(t[1]):
                    out.append(f'{pc + 1} 1')
                else:
                    val[t[1]] = 0
                fresh[t[1]] = True
            elif op == 'GOTO' and len(t) == 2:
                nxt = int(t[1]) - 1
            else:
                x = t[0] if len(t) == 3 and t[1] == '=' else t[1]
                if x not in val:
                    out.append(f'{pc + 1} 2')
                else:
                    fresh[x] = False
                    if len(t) == 3 and t[1] == '=':
                        val[x] = int(t[2])
                    elif op == 'GOTO':
                        if val[x] != 0:
                            nxt = int(t[2]) - 1
                    else:
                        val[x] += 1 if op == 'INC' else -1
            pc = nxt
    return '\n'.join(out)


def wrong_keep_value(s):
    # A correct re-declaration should reset the variable to zero; this keeps the old value.
    out = []
    for k, prog in enumerate(programs(s), 1):
        out.append(str(k))
        val, fresh, pc, steps = {}, {}, 0, 0
        while prog[pc][0].upper() != 'END' or len(prog[pc]) != 1:
            steps += 1
            if steps > STEP_CAP * 5:
                raise RuntimeError('loops forever')
            t = prog[pc]
            op = t[0].upper()
            nxt = pc + 1
            if op == 'DCL' and len(t) == 2:
                if fresh.get(t[1]):
                    out.append(f'{pc + 1} 1')
                else:
                    val.setdefault(t[1], 0)
                fresh[t[1]] = True
            elif op == 'GOTO' and len(t) == 2:
                nxt = int(t[1]) - 1
            else:
                x = t[0] if len(t) == 3 and t[1] == '=' else t[1]
                if x not in val:
                    out.append(f'{pc + 1} 2')
                else:
                    fresh[x] = False
                    if len(t) == 3 and t[1] == '=':
                        val[x] = int(t[2])
                    elif op == 'GOTO':
                        if val[x] > 0:
                            nxt = int(t[2]) - 1
                    else:
                        val[x] += 1 if op == 'INC' else -1
            pc = nxt
    return '\n'.join(out)


def spell(r, word):
    return r.choice((word.upper(), word.lower(), word.capitalize(), ''.join(r.choice((c.upper(), c.lower())) for c in word)))


def statement(r, n, names, line):
    x = r.choice(names)
    t = r.random()
    if t < 0.24:
        return [spell(r, 'dcl'), x]
    if t < 0.40:
        return [x, '=', str(r.choice((0, 1, 2, 3, r.randint(0, 9999))))]
    if t < 0.56:
        return [spell(r, 'inc'), x]
    if t < 0.74:
        return [spell(r, 'dec'), x]
    if t < 0.92:
        return [spell(r, 'goto'), x, str(r.randint(1, n))]
    if t < 0.97:
        return [spell(r, 'goto'), str(r.randint(line + 1, n))]
    return [spell(r, 'end')]


def program(r, n, names):
    while True:
        prog = [statement(r, n, names, k + 1) for k in range(n - 1)] + [[spell(r, 'end')]]
        errors = run(prog, STEP_CAP)
        if errors is not None and (n < 6 or len(errors) >= 2):
            return prog


def text(r, prog, messy):
    out = []
    for t in prog:
        if messy:
            out.append(' ' * r.randint(0, 3) + (' ' * r.randint(1, 3)).join(t) + ' ' * r.randint(0, 3))
        else:
            out.append(' '.join(t))
    return out


def fmt(r, progs, messy=False):
    lines = [str(len(progs))]
    for p in progs:
        lines.append(str(len(p)))
        lines += text(r, p, messy)
    return '\n'.join(lines) + '\n'


def cases(r):
    sample = ('2\n4\nDCL X\nINC X\nDCL X\nEND\n9\nDCL X\nINC X\nGOTO X 5\nDCL Y\nY = 100\nDCL X\nDCL X\n'
              'Y = 50\nEND\n')
    hand = [
        'End',
        'x = 5\nDcl x\nDcl x\nx = 5\nDcl x\nEnd',
        # a counted loop: line 3 runs three times, and each Dcl y after the first is an error
        'dcl i\ni = 3\ndcl y\ndec i\ngoto i 3\nend',
        # x and X are different variables
        'Dcl x\nInc X\nDcl X\nInc x\nDcl x\nDcl X\nEnd',
        # negative values do not jump; a correct re-declaration resets to zero
        'DCL a\nDEC a\nGOTO a 7\nINC a\nINC a\nGOTO a 8\nEND\nDCL a\nGOTO a 7\nA = 1\nEND',
        # an undeclared conditional goto is an error and falls through
        'Goto q 4\nGoto 5\nEnd\nq = 1\nDcl q\nGoto q 3\nEnd',
        # a repeated Dcl inside a loop reports an error on every round
        'dcl k\nk = 2\ndcl t\ndcl t\ndec k\ngoto k 4\nend',
        'DCL v\nv = 1\nGOTO 5\nDCL v\nDCL v\nGOTO v 7\nv = 9\nDCL v\nGOTO v 4\nEND',
    ]
    out = [sample, fmt(r, [[ln.split() for ln in h.split('\n')] for h in hand])]
    out.append(fmt(r, [program(r, r.randint(2, 8), 'xX') for _ in range(20)]))
    out.append(fmt(r, [program(r, r.randint(5, 15), 'ab') for _ in range(20)], True))
    out.append(fmt(r, [program(r, r.randint(8, 25), 'aAb') for _ in range(20)]))
    out.append(fmt(r, [program(r, r.randint(20, 60), 'pPqz') for _ in range(12)], True))
    out.append(fmt(r, [program(r, 100, names) for names in ('xy', 'xXy', 'abcd', 'nNmM', 'k') for _ in range(4)], True))
    # long counted loops: 6600 rounds of a three-line body, close to the 20000-statement cap
    slow = ['Dcl n', 'n = 6600', 'Dcl m', 'Dec n', 'Goto n 3'] + ['Inc z'] * 94 + ['END']
    out.append(fmt(r, [[ln.split() for ln in slow]] * 2 + [program(r, 100, 'uvw') for _ in range(3)]))
    return out
