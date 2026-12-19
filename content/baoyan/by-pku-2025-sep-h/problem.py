from math import comb

LEVEL = '困难'
TAGS = ['组合数学', '计数', '枚举']
SAMPLES = 1
MAX_N = (20, 40)


def groups(s):
    t = s.split()
    pos, out = 0, []
    while pos < len(t):
        n, k = int(t[pos]), int(t[pos + 1])
        out.append((k, t[pos + 2], t[pos + 3:pos + 3 + n]))
        pos += n + 3
    return out


def size(s):
    g = groups(s)
    return len(g), max(len(parts) for _, _, parts in g)


def count(k, first, last, parts):
    # A chain is a walk between the two clasp types that starts at `first` and ends at `last`.
    # LL and VV stay in place, LV and VL cross over, so the crossings alternate and are forced;
    # what is free is how the LL links are spread over the stops at L, and likewise for VV.
    have = {kind: parts.count(kind) for kind in ('LL', 'LV', 'VL', 'VV')}
    total = 0
    for b in range(have['LV'] + 1):
        c = b if first == last else b - 1 if first == 'L' else b + 1
        if c < 0 or c > have['VL'] or b + c > k:
            continue
        at_l, at_v = c + (first == 'L'), b + (first == 'V')
        for a in range(min(have['LL'], k - b - c) + 1):
            d = k - b - c - a
            if d > have['VV'] or (a and not at_l) or (d and not at_v):
                continue
            total += (comb(a + at_l - 1, a) if at_l else 1) * (comb(d + at_v - 1, d) if at_v else 1)
    return total


def answer(s, f):
    out = []
    for k, dial, parts in groups(s):
        ways = f(k, dial, parts)
        out.append(f'YES\n{ways}' if ways else 'NO')
    return '\n'.join(out)


def solve(s):
    return answer(s, lambda k, dial, parts: count(k, dial[1], dial[0], parts))


def wrong_dial_reversed(s):
    # Matches the dial's left clasp with the chain's left end and right with right.
    return answer(s, lambda k, dial, parts: count(k, dial[0], dial[1], parts))


def wrong_one_end(s):
    # Only checks that the dial can be attached before the chain, not after it.
    return answer(s, lambda k, dial, parts: count(k, dial[1], 'L', parts) + count(k, dial[1], 'V', parts))


def wrong_int_overflow(s):
    # Stores the count in a 32-bit signed integer.
    def f(k, dial, parts):
        v = count(k, dial[1], dial[0], parts) & 0xFFFFFFFF
        return v - (1 << 32) if v >= 1 << 31 else v
    return answer(s, f)


def fmt(g):
    return ''.join(f'{len(parts)} {k}\n{dial}\n' + '\n'.join(parts) + '\n' for k, dial, parts in g)


def cases(r):
    kinds = ('LL', 'LV', 'VL', 'VV')
    out = [fmt([(4, 'LV', ['LL', 'LV', 'VL', 'VL']), (4, 'VL', ['LL', 'LV', 'VL', 'VL'])])]
    out.append(fmt([(4, 'LV', ['LL', 'LL', 'LV', 'VL', 'VL']), (3, 'LL', ['LL', 'LV', 'VL', 'VV'])]))
    out.append(fmt([(1, d, [p]) for d in kinds for p in kinds]))
    out.append(fmt([(2, d, [p, q]) for d in ('LV', 'VV') for p in kinds for q in ('LV', 'VV')][:20]))
    for top in (5, 8, 12, 20):
        g = []
        for _ in range(20):
            n = r.randint(1, top)
            g.append((r.randint(1, n), r.choice(kinds), [r.choice(kinds) for _ in range(n)]))
        out.append(fmt(g))
    g = []
    for dial in kinds:
        parts = [kinds[i % 4] for i in range(40)]
        r.shuffle(parts)
        g += [(40, dial, parts), (39, dial, parts), (20, dial, parts)]
    out.append(fmt(g))
    g = [(40, 'LL', ['LL'] * 40), (40, 'VV', ['LL'] * 40), (40, 'VL', ['LV'] * 20 + ['VL'] * 20),
         (39, 'LV', ['LV'] * 20 + ['VL'] * 20), (39, 'VL', ['LV'] * 20 + ['VL'] * 20),
         (30, 'LL', ['LL'] * 14 + ['VV'] * 14 + ['LV'] * 6 + ['VL'] * 6),
         (40, 'VV', ['LL'] * 15 + ['VV'] * 15 + ['LV'] * 5 + ['VL'] * 5)]
    for _ in range(13):
        weights = [r.randint(1, 5) for _ in range(4)]
        parts = r.choices(kinds, weights, k=40)
        g.append((r.randint(20, 40), r.choice(kinds), parts))
    out.append(fmt(g))
    return out
