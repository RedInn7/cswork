import string

LEVEL = '简单'
TAGS = ['字符串', '双指针']
SAMPLES = 1
MAX_N = (5, 100000)


def pairs(s):
    return [line.split() for line in s.splitlines() if line.strip()]


def size(s):
    p = pairs(s)
    return len(p), max(len(w) for pair in p for w in pair)


def solve(s):
    out = []
    for a, b in pairs(s):
        it = iter(b)
        out.append('Yes' if all(ch in it for ch in a) else 'No')
    return '\n'.join(out)


def wrong_ignore_case(s):
    # Lowercases both strings first, but the comparison is case-sensitive.
    out = []
    for a, b in pairs(s):
        it = iter(b.lower())
        out.append('Yes' if all(ch in it for ch in a.lower()) else 'No')
    return '\n'.join(out)


def wrong_substring(s):
    # Tests for a contiguous substring instead of a subsequence.
    return '\n'.join('Yes' if a in b else 'No' for a, b in pairs(s))


def wrong_count_letters(s):
    # Only checks that t has enough of every character, ignoring the order.
    out = []
    for a, b in pairs(s):
        out.append('Yes' if all(a.count(ch) <= b.count(ch) for ch in set(a)) else 'No')
    return '\n'.join(out)


def fmt(p):
    return ''.join(f'{a} {b}\n' for a, b in p)


def cases(r):
    alpha = string.ascii_letters + string.digits
    word = lambda n, chars=alpha: ''.join(r.choice(chars) for _ in range(n))

    def sub(t, n):
        return ''.join(t[i] for i in sorted(r.sample(range(len(t)), n)))

    out = [fmt([('sequence', 'subsequence'), ('person', 'compression'),
                ('VERDI', 'vivaVittorioEmanueleReDiItalia'), ('caseDoesMatter', 'CaseDoesMatter')])]
    out.append(fmt([('a', 'a'), ('a', 'b'), ('ab', 'ba'), ('abc', 'ab'), ('aa', 'a')]))
    out.append(fmt([('ace', 'abcde'), ('aec', 'abcde'), ('A1', 'a1A1'), ('x9', 'X9x8'), ('2025', '2x0y2z5')]))
    out.append(fmt([('abcabc', 'abc'), ('aab', 'aba'), ('zz', 'zaz')]))
    for _ in range(3):
        p = []
        for _ in range(5):
            t = word(r.randint(1, 30), 'abAB01')
            a = sub(t, r.randint(1, len(t))) if r.random() < 0.5 else word(r.randint(1, 6), 'abAB01')
            p.append((a, t))
        out.append(fmt(p))
    t = word(2000)
    a = sub(t, 700)
    out.append(fmt([(a, t), (a[::-1], t), (a.swapcase(), t), (t, a), (t, t)]))
    big = word(100000)
    part = sub(big, 50000)
    miss = sub(big, 99999)
    out.append(fmt([(big, big), (part, big), (miss, big), (big[1:] + big[0], big), ('a' * 9, 'a' * 8)]))
    low = word(100000, 'ab')
    out.append(fmt([(low[::2], low), ('a' * 50000 + 'b', 'a' * 50000 + 'c' * 49999 + 'b'),
                    ('ab' * 50000, 'ba' * 50000), ('b' * 100000, 'b' * 99999 + 'B')]))
    return out
