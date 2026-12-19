LEVEL = '简单'
TAGS = ['贪心']
SAMPLES = 1
MAX_N = 10000


def read(s):
    t = list(map(int, s.split()))
    return t[1], [(t[k], t[k + 1]) for k in range(2, 2 + 2 * t[0], 2)]


def solve(s):
    fee, weeks = read(s)
    total, best = 0, float('inf')
    for cost, need in weeks:
        best = min(cost, best + fee)
        total += best * need
    return str(total)


def wrong_never_store(s):
    # Always produces in the week of delivery.
    _, weeks = read(s)
    return str(sum(cost * need for cost, need in weeks))


def wrong_previous_week_only(s):
    # Compares with the previous week's production cost only, not with the best price carried forward.
    fee, weeks = read(s)
    total, before = 0, float('inf')
    for cost, need in weeks:
        total += min(cost, before + fee) * need
        before = cost
    return str(total)


def wrong_int32(s):
    # Accumulates the total in a signed 32-bit integer.
    total = int(solve(s))
    return str((total + 2 ** 31) % 2 ** 32 - 2 ** 31)


def fmt(fee, weeks):
    return f'{len(weeks)} {fee}\n' + ''.join(f'{c} {y}\n' for c, y in weeks)


def cases(r):
    out = [fmt(5, [(88, 200), (89, 400), (97, 300), (91, 500)])]
    out.append(fmt(1, [(1, 0)]))
    out.append(fmt(100, [(5000, 10000)]))
    out.append(fmt(1, [(1, 3), (100, 3), (100, 3)]))
    out.append(fmt(10, [(5, 1), (15, 1), (26, 1), (30, 1)]))
    out.append(fmt(3, [(9, 4), (8, 4), (7, 4), (6, 4)]))
    out.append(fmt(2, [(1, 0), (50, 7), (50, 0), (50, 7)]))
    out.append(fmt(100, [(1, 5), (5000, 5), (5000, 5)]))
    out.append(fmt(7, [(20, 9), (27, 9), (34, 9), (41, 9)]))
    for n, fee, top, need in [(6, 2, 20, 5), (10, 1, 30, 9), (50, 3, 100, 100), (500, 10, 5000, 10000),
                              (10000, 1, 5000, 10000), (10000, 100, 5000, 10000), (10000, 5, 5000, 3)]:
        out.append(fmt(fee, [(r.randint(1, top), r.randint(0, need)) for _ in range(n)]))
    out.append(fmt(100, [(5000, 10000)] * 10000))
    out.append(fmt(1, [(1, 10000)] + [(5000, 10000)] * 9999))
    out.append(fmt(1, [(5000 - k // 2, 10000) for k in range(10000)]))
    out.append(fmt(1, [(1 + k // 2, r.randint(0, 10000)) for k in range(10000)]))
    out.append(fmt(50, [(1, 0)] * 10000))
    return out
