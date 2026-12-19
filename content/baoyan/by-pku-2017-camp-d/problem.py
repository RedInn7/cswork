LEVEL = '简单'
TAGS = ['枚举', '搜索']
SAMPLES = 1
MAX_N = 100


def read(s):
    rows = [line.split() for line in s.split('\n') if line.strip()]
    return [(int(a), b) for a, b in rows[:-1]]


def size(s):
    return len(read(s))


def crack(target, letters, order, distinct=True):
    # Tries v, w, x, y in the given order and looks the matching z up directly.
    vals = [ord(c) - 64 for c in order(letters)]
    fifth = {v ** 5: v for v in vals}
    for v in vals:
        for w in vals:
            if distinct and w == v:
                continue
            a = target - v + w * w
            for x in vals:
                if distinct and x in (v, w):
                    continue
                b = a - x ** 3
                for y in vals:
                    if distinct and y in (v, w, x):
                        continue
                    z = fifth.get(b + y ** 4)
                    if z and not (distinct and z in (v, w, x, y)):
                        return ''.join(chr(64 + k) for k in (v, w, x, y, z))
    return 'no solution'


def solve(s):
    return '\n'.join(crack(t, a, lambda a: sorted(a, reverse=True)) for t, a in read(s))


def wrong_smallest(s):
    # Reports the lexicographically smallest solution.
    return '\n'.join(crack(t, a, sorted) for t, a in read(s))


def wrong_input_order(s):
    # Enumerates the letters in the order they are given and stops at the first hit.
    return '\n'.join(crack(t, a, list) for t, a in read(s))


def wrong_reuses_letters(s):
    # Lets one letter fill several positions.
    return '\n'.join(crack(t, a, lambda a: sorted(a, reverse=True), False) for t, a in read(s))


ALPHA = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'


def value(word):
    v, w, x, y, z = (ord(c) - 64 for c in word)
    return v - w ** 2 + x ** 3 - y ** 4 + z ** 5


def query(r, count, pool=ALPHA, hit=True):
    while True:
        letters = r.sample(pool, count)
        target = value(r.sample(letters, 5)) if hit else r.randint(1, 11999999)
        if 0 < target < 12000000:
            return target, ''.join(letters)


def fmt(qs):
    return ''.join(f'{t} {a}\n' for t, a in qs) + '0 END\n'


def cases(r):
    out = [fmt([(1, 'ABCDEFGHIJKL'), (11700519, 'ZAYEXIWOVU'), (3072997, 'SOUGHT'), (1234567, 'THEQUICKFROG')])]
    out.append(fmt([(1, 'ABCDE')]))
    out.append(fmt([(value('EDCBA'), 'ABCDE'), (value('ABCDE'), 'EDCBA'), (11999999, 'VWXYZ')]))
    out.append(fmt([(value('ZYXWV'), 'VWXYZ'), (value('VWXYZ'), 'ZYXWV'), (25, 'ABCDEFGHIJKL'), (1, 'LKJIHGFEDCBA')]))
    out.append(fmt([query(r, r.randint(5, 12), 'ABCDEFGHIJKLMNOP') for _ in range(20)]))
    out.append(fmt([query(r, 12, 'ABCDEFGHIJKLMN') for _ in range(40)] + [(t, 'ABCDEFGHIJKL') for t in range(1, 21)]))
    out.append(fmt([query(r, r.randint(5, 7)) for _ in range(30)] + [query(r, 12, hit=False) for _ in range(30)]))
    out.append(fmt([query(r, 12) for _ in range(60)] + [query(r, 12, 'ABCDEFGHIJKLM', hit=False) for _ in range(40)]))
    out.append(fmt([query(r, 12, 'ABCDEFGHIJKLMNOPQ', hit=k % 3 > 0) for k in range(100)]))
    return out
