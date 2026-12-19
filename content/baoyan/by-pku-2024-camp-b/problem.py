LEVEL = '简单'
TAGS = ['计数', '排序', '模拟']
SAMPLES = 1
MAX_N = 9999


def posts(s):
    rows = [list(map(int, line.split())) for line in s.split('\n')[1:] if line.strip()]
    return [(row[0], row[2:2 + row[1]]) for row in rows]


def focus(data):
    count = [0] * 101
    for _, named in data:
        for b in named:
            count[b] += 1
    return count.index(max(count))


def solve(s):
    data = posts(s)
    top = focus(data)
    fans = sorted({a for a, named in data if top in named})
    return f'{top}\n{" ".join(map(str, fans))}'


def wrong_repeats_senders(s):
    # Lists a sender once per post instead of once in total.
    data = posts(s)
    top = focus(data)
    fans = sorted(a for a, named in data if top in named)
    return f'{top}\n{" ".join(map(str, fans))}'


def wrong_text_order(s):
    # Sorts the ids as strings, so 10 comes before 9.
    data = posts(s)
    top = focus(data)
    fans = sorted({str(a) for a, named in data if top in named})
    return f'{top}\n{" ".join(fans)}'


def wrong_counts_senders(s):
    # Picks the account that posts most instead of the one named most.
    data = posts(s)
    count = [0] * 101
    for a, _ in data:
        count[a] += 1
    top = count.index(max(count))
    fans = sorted({a for a, named in data if top in named})
    return f'{top}\n{" ".join(map(str, fans))}'


def fmt(data):
    return f'{len(data)}\n' + ''.join(' '.join(map(str, [a, len(named)] + named)) + '\n' for a, named in data)


def build(r, n, ids, kmax):
    data = [(r.choice(ids), r.sample(ids, r.randint(0, min(kmax, len(ids))))) for _ in range(n - 1)]
    count = [0] * 101
    for _, named in data:
        for b in named:
            count[b] += 1
    # One more post naming a current leader makes the leader unique.
    data.append((r.choice(ids), [count.index(max(count))]))
    r.shuffle(data)
    return fmt(data)


def cases(r):
    everyone = list(range(1, 101))
    out = [fmt([(1, [3, 4]), (1, []), (90, [1, 2, 4]), (4, [3, 2]), (2, [3])])]
    out.append(fmt([(7, []), (7, [7])]))
    out.append(fmt([(100, [1]), (9, [1]), (10, [1]), (9, [1, 2])]))
    out.append(fmt([(5, [6]), (5, [6]), (5, [6, 7]), (6, [7])]))
    for n, ids, kmax in [(2, [1, 2], 2), (10, [1, 2, 3], 3), (30, list(range(5, 15)), 4), (200, everyone, 20),
                         (1000, list(range(90, 101)), 5), (3000, everyone, 3), (9999, everyone, 20),
                         (9999, everyone[:30], 2)]:
        out.append(build(r, n, ids, kmax))
    return out
