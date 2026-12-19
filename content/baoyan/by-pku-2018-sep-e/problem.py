LEVEL = '中等'
TAGS = ['有序集合', '二分查找', '链表']
SAMPLES = 1
MAX_N = 80000

FOUNDER = (1000000000, 1)


def newcomers(s):
    t = s.split()
    return [(int(t[k]), int(t[k + 1])) for k in range(1, 2 * int(t[0]) + 1, 2)]


def matches(s, pick):
    # pick(strength, below, above) returns the chosen member; below is None when nobody is weaker.
    # Offline: everybody sorted by strength in a linked list, newcomers unlinked latest first.
    people = newcomers(s)
    order = sorted((strength, who) for who, strength in people) + [FOUNDER]
    place = {who: k for k, (_, who) in enumerate(order)}
    prev = list(range(-1, len(order) - 1))
    nxt = list(range(1, len(order) + 1))
    out = []
    for who, strength in reversed(people):
        k = place[who]
        lo, hi = prev[k], nxt[k]
        out.append(f'{who} {pick(strength, order[lo] if lo >= 0 else None, order[hi])[1]}')
        nxt[lo] = hi  # lo == -1 writes the unused last slot
        prev[hi] = lo
    return '\n'.join(reversed(out))


def solve(s):
    return matches(s, lambda x, lo, hi: lo if lo and x - lo[0] <= hi[0] - x else hi)


def wrong_tie_to_stronger(s):
    # On equal gaps takes the stronger member.
    return matches(s, lambda x, lo, hi: lo if lo and x - lo[0] < hi[0] - x else hi)


def wrong_weaker_if_any(s):
    # Takes the nearest weaker member whenever one exists, without comparing gaps.
    return matches(s, lambda x, lo, hi: lo or hi)


def wrong_latest_neighbour(s):
    # Compares only with the previous newcomer and the founder instead of all members.
    out, last = [], None
    for who, strength in newcomers(s):
        if last and abs(strength - last[0]) <= FOUNDER[0] - strength:
            out.append(f'{who} {last[1]}')
        else:
            out.append(f'{who} 1')
        last = (strength, who)
    return '\n'.join(out)


def fmt(people):
    return f'{len(people)}\n' + ''.join(f'{a} {b}\n' for a, b in people)


def cases(r):
    out = [fmt([(2, 1), (3, 3), (4, 2)])]
    out.append(fmt([(7, 999999999)]))
    out.append(fmt([(2, 1)]))
    out.append(fmt([(5, 500000000), (9, 750000000), (3, 250000000), (8, 625000000), (4, 375000000), (6, 999999999)]))
    out.append(fmt([(10, 10), (20, 30), (30, 20), (40, 40), (50, 35), (60, 25), (70, 15), (80, 5), (90, 45)]))
    out.append(fmt([(k + 2, k + 1) for k in range(12)]))
    out.append(fmt([(k + 2, 999999999 - k) for k in range(12)]))
    for n, top in [(8, 12), (30, 40), (200, 400), (3000, 6000)]:
        ids = r.sample(range(2, 10 * n), n)
        out.append(fmt(list(zip(ids, r.sample(range(1, top + 1), n)))))
    # Even strengths first, then odd ones: every later newcomer sits exactly between two members.
    even = r.sample(range(2, 20001, 2), 10000)
    odd = r.sample(range(3, 20000, 2), 9999)
    out.append(fmt(list(zip(r.sample(range(2, 10 ** 9 + 1), 19999), even + odd))))
    out.append(fmt(list(zip(r.sample(range(2, 10 ** 9 + 1), 40000), r.sample(range(1, 10 ** 9), 40000)))))
    out.append(fmt(list(zip(r.sample(range(2, 80002), 80000), r.sample(range(1, 100000), 80000)))))
    out.append(fmt([(k + 2, 80000 - k) for k in range(80000)]))
    return out
