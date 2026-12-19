from itertools import groupby

LEVEL = '简单'
TAGS = ['字符串', '模拟']
SAMPLES = 1
MAX_N = 199


def size(s):
    return len(s.strip())


def solve(s):
    best, run = '', 0
    for ch, block in groupby(s.strip()):
        k = len(list(block))
        if k > run:
            best, run = ch, k
    return f'{best} {run}'


def wrong_last_tie(s):
    # Uses >= when comparing, so a later run of the same length replaces the earliest one.
    best, run = '', 0
    for ch, block in groupby(s.strip()):
        k = len(list(block))
        if k >= run:
            best, run = ch, k
    return f'{best} {run}'


def wrong_miss_tail(s):
    # Only settles a run when the character changes, so the final run is never compared.
    t = s.strip()
    best, run, cur = t[0], 1, 1
    for i in range(1, len(t)):
        if t[i] == t[i - 1]:
            cur += 1
        else:
            if cur > run:
                best, run = t[i - 1], cur
            cur = 1
    return f'{best} {run}'


def wrong_total_count(s):
    # Counts every occurrence of a character instead of consecutive ones.
    t = s.strip()
    best = max(dict.fromkeys(t), key=t.count)
    return f'{best} {t.count(best)}'


def cases(r):
    out = ['aaaaadbbbbbcccccccdddddddddd']
    out += ['a', 'ab', 'aab', 'abb', 'aabb', 'abab', 'aabbba', 'abcabcabcaa', 'aAaAAaa', 'xxyyxxyyy', '1122233311', '#!!##!!!']
    out.append('z' * 199)
    out.append('ab' * 99 + 'a')
    out.append('p' * 99 + 'q' + 'p' * 99)
    out.append('m' * 66 + 'n' * 66 + 'k' * 67)
    out.append('m' * 67 + 'n' * 66 + 'm' * 66)
    alphabet = ''.join(map(chr, range(33, 127)))
    for n, letters in [(20, 'ab'), (50, 'abc'), (120, 'xy'), (199, 'ab'), (199, 'abc'), (199, alphabet), (198, '01')]:
        out.append(''.join(r.choice(letters) for _ in range(n)))
    for _ in range(4):
        parts, left = [], 199
        while left:
            k = min(left, r.randint(1, 9))
            parts.append(r.choice('abcd') * k)
            left -= k
        out.append(''.join(parts))
    return out
