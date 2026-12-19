LEVEL = '简单'
TAGS = ['字符串', '模拟']
SAMPLES = 2
MAX_N = 13


def size(s):
    return len(s.strip())


def check(code):
    digits = [int(ch) for ch in code[:11] if ch != '-']
    return 'X' if (v := sum((k + 1) * d for k, d in enumerate(digits)) % 11) == 10 else str(v)


def solve(s):
    code = s.strip()
    c = check(code)
    return 'Right' if code[-1] == c else code[:-1] + c


def wrong_no_x(s):
    # Prints the remainder 10 as two digits instead of X.
    code = s.strip()
    digits = [int(ch) for ch in code[:11] if ch != '-']
    c = str(sum((k + 1) * d for k, d in enumerate(digits)) % 11)
    return 'Right' if code[-1] == c else code[:-1] + c


def wrong_weights_from_zero(s):
    # Multiplies by 0..8 instead of 1..9.
    code = s.strip()
    digits = [int(ch) for ch in code[:11] if ch != '-']
    v = sum(k * d for k, d in enumerate(digits)) % 11
    c = 'X' if v == 10 else str(v)
    return 'Right' if code[-1] == c else code[:-1] + c


def wrong_bare_check(s):
    # Prints only the corrected check character, not the whole code.
    code = s.strip()
    c = check(code)
    return 'Right' if code[-1] == c else c


def fmt(digits, last):
    d = ''.join(map(str, digits))
    return f'{d[0]}-{d[1:4]}-{d[4:]}-{last}\n'


def cases(r):
    out = ['0-670-82162-4\n', '0-670-82162-0\n']
    out += ['0-000-00000-0\n', '0-000-00000-X\n', '9-999-99999-9\n', '9-999-99999-X\n', '0-000-00001-X\n']
    seen = {'right': 0, 'x_right': 0, 'x_wrong': 0, 'to_x': 0, 'wrong': 0}
    while min(seen.values()) < 4:
        digits = [r.randint(0, 9) for _ in range(9)]
        c = check(fmt(digits, '0'))
        last = c if r.random() < 0.4 else r.choice('0123456789X')
        kind = ('x_right' if c == 'X' else 'right') if last == c else 'to_x' if c == 'X' else 'x_wrong' if last == 'X' else 'wrong'
        if seen[kind] < 4:
            seen[kind] += 1
            out.append(fmt(digits, last))
    return out
