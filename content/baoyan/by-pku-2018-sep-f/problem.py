LEVEL = '中等'
TAGS = ['图', '最短路', 'Floyd']
SAMPLES = 1
MAX_N = (10, 30)


def tables(s):
    # Each case: (n, [(source, rate, destination)]) with currencies numbered from 0.
    t = s.split()
    out, pos = [], 0
    while t[pos] != '0':
        n = int(t[pos])
        index = {name: k for k, name in enumerate(t[pos + 1:pos + 1 + n])}
        pos += 1 + n
        m = int(t[pos])
        rows = [(index[t[pos + 1 + 3 * k]], float(t[pos + 2 + 3 * k]), index[t[pos + 3 + 3 * k]]) for k in range(m)]
        pos += 1 + 3 * m
        out.append((n, rows))
    return out


def size(s):
    data = tables(s)
    return len(data), max(n for n, _ in data)


def report(flags):
    return '\n'.join(f'Case {k}: {"Yes" if yes else "No"}' for k, yes in enumerate(flags, 1))


def profit(n, rows, scale=1.0):
    d = [[0.0] * n for _ in range(n)]
    for a, rate, b in rows:
        d[a][b] = rate * scale
    for k in range(n):
        dk = d[k]
        for i in range(n):
            via = d[i][k]
            if via:
                di = d[i]
                for j in range(n):
                    if via * dk[j] > di[j]:
                        di[j] = via * dk[j]
        if any(d[i][i] > 1 for i in range(n)):
            return True
    return False


def solve(s):
    return report(profit(n, rows) for n, rows in tables(s))


def wrong_keeps_matrix(s):
    # Never clears the rate matrix: rates of earlier cases stay in place.
    flags, kept = [], {}
    for n, rows in tables(s):
        kept.update(((a, b), rate) for a, rate, b in rows)
        flags.append(profit(30, [(a, rate, b) for (a, b), rate in kept.items()]))
    return report(flags)


def wrong_from_first_currency(s):
    # Bellman-Ford started from the first currency only: a cycle it cannot reach goes unnoticed.
    def bad(n, rows):
        have = [0.0] * n
        have[0] = 1.0
        for _ in range(n - 1):
            for a, rate, b in rows:
                have[b] = max(have[b], have[a] * rate)
        return any(have[a] * rate > have[b] for a, rate, b in rows)

    return report(bad(n, rows) for n, rows in tables(s))


def wrong_round_trips(s):
    # Looks only at going to another currency and straight back.
    def bad(n, rows):
        rate = {(a, b): x for a, x, b in rows}
        return any(x * rate.get((b, a), 0) > 1 for (a, b), x in rate.items())

    return report(bad(n, rows) for n, rows in tables(s))


def fmt(data):
    # data: list of (names, [(source index, rate text, destination index)])
    blocks = []
    for names, rows in data:
        lines = [str(len(names))] + names + [str(len(rows))]
        lines += [f'{names[a]} {rate} {names[b]}' for a, rate, b in rows]
        blocks.append('\n'.join(lines) + '\n')
    return '\n'.join(blocks) + '0\n'


SYLLABLES = ['Do', 'Lar', 'Eu', 'Ro', 'Yen', 'Pe', 'So', 'Fran', 'Mark', 'Li', 'Ra', 'Kro', 'Na', 'Ru', 'Pi', 'Won', 'Bat', 'Zlo', 'Ty']


def cases(r):
    def names(n):
        seen = set()
        while len(seen) < n:
            seen.add(''.join(r.choice(SYLLABLES) for _ in range(r.randint(1, 3))))
        return r.sample(sorted(seen), n)

    def text(x):
        return f'{max(1, min(10000, x)) / 100:.2f}'

    def steady(n, m, loss):
        # Rates follow hidden prices with a loss on every exchange, so no cycle gains.
        price = [r.uniform(1, 9) for _ in range(n)]
        pairs = r.sample([(a, b) for a in range(n) for b in range(n) if a != b], m)
        return [(a, text(int(price[a] / price[b] * r.uniform(loss, 0.995) * 100)), b) for a, b in pairs]

    def with_ring(n, m, loss, length, gain, start=0):
        # The same, plus one ring of the given length whose product is about gain.
        rows = {(a, b): x for a, x, b in steady(n, m, loss)}
        ring = r.sample(range(start, n), length)
        price = [r.uniform(1, 9) for _ in range(n)]
        for a, b in zip(ring, ring[1:] + ring[:1]):
            rows[(a, b)] = text(round(price[a] / price[b] * gain ** (1 / length) * 100))
        rows = [(a, x, b) for (a, b), x in rows.items()]
        r.shuffle(rows)
        return rows

    def stable(rows, n):
        nums = [(a, float(x), b) for a, x, b in rows]
        return profit(n, nums, 1.000001) == profit(n, nums, 0.999999)

    def pick(make, n):
        while True:
            rows = make()
            if stable(rows, n):
                return names(n), rows

    usd = ['USDollar', 'BritishPound', 'FrenchFranc']
    out = [fmt([(usd, [(0, '0.5', 1), (1, '10.0', 2), (2, '0.21', 0)]),
                (usd, [(0, '0.5', 1), (0, '4.9', 2), (1, '10.0', 2), (1, '1.99', 0), (2, '0.09', 1), (2, '0.19', 0)])])]
    out.append(fmt([(['Gold'], []), (['A', 'B'], []), (['A', 'B'], [(0, '2', 1)]), (['A', 'B'], [(0, '2', 1), (1, '0.51', 0)]),
                    (['A', 'B'], [(1, '0.49', 0), (0, '2', 1)]), (['a', 'A', 'aA'], [(0, '100', 1), (1, '100', 2), (2, '0.01', 0)]),
                    (['X', 'Y', 'Z'], [(1, '1.5', 2), (2, '0.7', 1)]), (['X', 'Y', 'Z'], [(0, '0.01', 1), (1, '3', 2), (2, '0.34', 1)])]))
    out.append(fmt([pick(lambda n=n: steady(n, r.randint(0, n * (n - 1)), 0.9), n) for n in [r.randint(2, 6) for _ in range(10)]]))
    out.append(fmt([pick(lambda n=n: with_ring(n, r.randint(0, n * (n - 1) // 2), 0.8, r.randint(2, n), r.uniform(1.02, 1.3)), n)
                    for n in [r.randint(3, 7) for _ in range(10)]]))
    # Rings that stay away from the first currency.
    out.append(fmt([pick(lambda n=n: with_ring(n, 0, 0.8, r.randint(2, n - 1), 1.2, 1) + [(0, '1.00', 1)], n)
                    for n in [r.randint(4, 12) for _ in range(10)]]))
    # Long rings and nothing else.
    out.append(fmt([pick(lambda n=n: with_ring(n, 0, 0.8, n, gain), n) for n, gain in [(30, 1.1), (30, 0.9), (29, 1.01), (17, 1.3), (30, 1.5)]]))
    out.append(fmt([pick(lambda: steady(30, 870, 0.97), 30) for _ in range(5)] +
                   [pick(lambda: with_ring(30, 600, 0.9, 30, 1.05), 30) for _ in range(5)]))
    out.append(fmt([pick(lambda: with_ring(30, r.randint(100, 870), 0.7, r.randint(3, 30), r.uniform(1.01, 1.1)), 30) for _ in range(5)] +
                   [pick(lambda: steady(30, r.randint(100, 870), 0.99), 30) for _ in range(5)]))
    return out
