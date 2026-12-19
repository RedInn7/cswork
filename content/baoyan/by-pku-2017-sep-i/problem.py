LEVEL = '中等'
TAGS = ['二分答案', '贪心']
SAMPLES = 1
MAX_N = 100000


def parse(s):
    n, m, *a = map(int, s.split())
    return m, a[:n]


def months(a, cap, stop):
    used, run = 1, 0
    for x in a:
        if run + x > cap:
            used += 1
            run = x
            if used > stop:
                break
        else:
            run += x
    return used


def solve(s):
    m, a = parse(s)
    lo, hi = max(a), sum(a)
    while lo < hi:
        mid = (lo + hi) // 2
        if months(a, mid, m) <= m:
            hi = mid
        else:
            lo = mid + 1
    return str(lo)


def wrong_low_bound(s):
    # Starts the search at 0, where the greedy check lets one day exceed the cap.
    m, a = parse(s)
    lo, hi = 0, sum(a)
    while lo < hi:
        mid = (lo + hi) // 2
        if months(a, mid, m) <= m:
            hi = mid
        else:
            lo = mid + 1
    return str(lo)


def wrong_average(s):
    # Takes the larger of the biggest day and the average month.
    m, a = parse(s)
    return str(max(max(a), -(-sum(a) // m)))


def wrong_closes_at_cap(s):
    # Closes a month as soon as it reaches the cap, not only when it would exceed it.
    m, a = parse(s)

    def used(cap):
        count, run = 1, 0
        for x in a:
            if run + x >= cap:
                count += 1
                run = x
            else:
                run += x
        return count

    lo, hi = max(a), sum(a) + 1
    while lo < hi:
        mid = (lo + hi) // 2
        if used(mid) <= m:
            hi = mid
        else:
            lo = mid + 1
    return str(lo)


def fmt(m, a):
    return f'{len(a)} {m}\n' + ''.join(f'{x}\n' for x in a)


def cases(r):
    out = [fmt(5, [100, 400, 300, 100, 500, 101, 400])]
    out += [fmt(1, [1]), fmt(1, [10000]), fmt(1, [3, 4, 5]), fmt(3, [3, 4, 5]), fmt(2, [1, 1, 1, 10000]),
            fmt(2, [5, 5, 5, 5]), fmt(3, [9, 1, 1, 1, 1, 9]), fmt(2, [10000, 1, 1, 1])]
    for _ in range(6):
        n = r.randint(2, 12)
        out.append(fmt(r.randint(1, n), [r.randint(1, 20) for _ in range(n)]))
    for n in (100, 1000, 5000):
        out.append(fmt(r.randint(2, n // 3), [r.randint(1, 10000) for _ in range(n)]))
    n = 100000
    out.append(fmt(1, [10000] * n))
    out.append(fmt(n, [r.randint(1, 10000) for _ in range(n)]))
    out.append(fmt(2, [r.randint(9000, 10000) for _ in range(n)]))
    out.append(fmt(r.randint(100, 1000), [r.randint(1, 10000) for _ in range(n)]))
    out.append(fmt(40000, [r.choice((1, 10000)) for _ in range(n)]))
    return out
