LEVEL = '简单'
TAGS = ['数学', '进制转换', '字符串']
SAMPLES = 1
MAX_N = 2 ** 31 - 1
DIGITS = '0123456789ABCDEF'


def size(s):
    a, n, b = s.split()
    return int(n, int(a))


def write(v, b):
    out = ''
    while v:
        out = DIGITS[v % b] + out
        v //= b
    return out


def solve(s):
    a, n, b = s.split()
    return write(int(n, int(a)), int(b)) or '0'


def wrong_zero(s):
    # The division loop never runs for 0, so nothing is printed.
    a, n, b = s.split()
    return write(int(n, int(a)), int(b))


def wrong_lowercase_output(s):
    # Prints the letters in lower case.
    return solve(s).lower()


def wrong_upper_input_only(s):
    # Reads a letter digit as c - 'A' + 10, which is wrong for lower-case letters.
    a, n, b = s.split()
    v = 0
    for c in n:
        v = v * int(a) + (int(c) if c.isdigit() else ord(c) - ord('A') + 10)
    return write(v, int(b)) or '0'


def wrong_not_reversed(s):
    # Prints the remainders in the order they are produced.
    return solve(s)[::-1]


def cases(r):
    def line(a, v, b, case):
        n = write(v, a) or '0'
        if case == 'lower':
            n = n.lower()
        elif case == 'mixed':
            n = ''.join(c.lower() if r.random() < 0.5 else c for c in n)
        return f'{a} {n} {b}\n'

    top = 2 ** 31 - 1
    out = ['15 Aab3 7\n']
    out += [line(*t) for t in [
        (10, 0, 2, 'upper'), (2, 0, 16, 'upper'), (16, 255, 2, 'lower'), (2, 1, 2, 'upper'), (10, 10, 16, 'upper'),
        (16, top, 2, 'upper'), (2, top, 16, 'upper'), (16, top, 10, 'lower'), (10, top, 16, 'upper'),
        (10, top, 10, 'upper'), (16, 0xABCDEF, 16, 'mixed'), (16, 0xFACE, 11, 'lower'), (7, top, 13, 'upper'),
        (12, 143, 12, 'lower'), (16, 4096, 16, 'upper'), (3, 2 ** 30, 2, 'upper'), (16, 2 ** 31 - 2, 15, 'mixed'),
    ]]
    for _ in range(12):
        out.append(line(r.randint(2, 16), r.randint(0, top), r.randint(2, 16), r.choice(['upper', 'lower', 'mixed'])))
    for _ in range(4):
        out.append(line(r.randint(11, 16), r.randint(0, 5000), r.randint(11, 16), 'mixed'))
    return out
