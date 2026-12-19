LEVEL = '中等'
TAGS = ['图', '拓扑排序']
SAMPLES = 1
MAX_N = (26, 1000, 20)


def instances(s):
    tok = s.split()
    out, pos = [], 0
    while tok[pos] != '0':
        n, m = int(tok[pos]), int(tok[pos + 1])
        out.append((n, [(ord(t[0]) - 65, ord(t[2]) - 65) for t in tok[pos + 2:pos + 2 + m]]))
        pos += m + 2
    return out


def size(s):
    data = instances(s)
    return max(n for n, _ in data), max(len(rel) for _, rel in data), len(data)


def verdict(n, rel):
    # above[x]: bitmask of the letters known to be greater than x.
    above, known = [0] * n, 0
    for step, (a, b) in enumerate(rel, 1):
        if above[b] >> a & 1:
            return f'Inconsistency found after {step} relations.'
        gain = above[b] | 1 << b
        for x in range(n):
            if x == a or above[x] >> a & 1:
                known += bin(gain & ~above[x]).count('1')
                above[x] |= gain
        if known == n * (n - 1) // 2:
            order = sorted(range(n), key=lambda x: -bin(above[x]).count('1'))
            return f'Sorted sequence determined after {step} relations: {"".join(chr(65 + x) for x in order)}.'
    return 'Sorted sequence cannot be determined.'


def solve(s):
    return '\n'.join(verdict(n, rel) for n, rel in instances(s))


def kahn(n, edges):
    # Returns (has a cycle, order found, whether the order was forced at every step).
    indeg = [0] * n
    for _, b in edges:
        indeg[b] += 1
    ready = [x for x in range(n) if not indeg[x]]
    order, forced = [], True
    while ready:
        forced = forced and len(ready) == 1
        x = ready.pop()
        order.append(x)
        for a, b in edges:
            if a == x:
                indeg[b] -= 1
                if not indeg[b]:
                    ready.append(b)
    return len(order) < n, order, forced


def wrong_contradiction_first(s):
    # Looks for a contradiction over all relations before asking whether the order was already fixed earlier.
    out = []
    for n, rel in instances(s):
        line = None
        for step in range(1, len(rel) + 1):
            if kahn(n, rel[:step])[0]:
                line = f'Inconsistency found after {step} relations.'
                break
        if line is None:
            line = verdict(n, rel)
        out.append(line)
    return '\n'.join(out)


def wrong_any_order(s):
    # Accepts a topological order as soon as every letter has been mentioned, without checking that it is unique.
    out = []
    for n, rel in instances(s):
        line = 'Sorted sequence cannot be determined.'
        for step in range(1, len(rel) + 1):
            cyclic, order, _ = kahn(n, rel[:step])
            if cyclic:
                line = f'Inconsistency found after {step} relations.'
                break
            if len({x for pair in rel[:step] for x in pair}) == n:
                line = f'Sorted sequence determined after {step} relations: {"".join(chr(65 + x) for x in order)}.'
                break
        out.append(line)
    return '\n'.join(out)


def fmt(data):
    return ''.join(f'{n} {len(rel)}\n' + ''.join(f'{chr(65 + a)}<{chr(65 + b)}\n' for a, b in rel) for n, rel in data) + '0 0\n'


def make(r, n, m, kind):
    perm = r.sample(range(n), n)

    def agree():
        i, j = sorted(r.sample(range(n), 2))
        return perm[i], perm[j]

    chain = list(zip(perm, perm[1:]))
    r.shuffle(chain)
    if kind == 'sparse':
        rel = [agree() for _ in range(m)]
    elif kind == 'chain':
        rel = [agree() for _ in range(m - len(chain))] + chain
        r.shuffle(rel)
    elif kind == 'late-clash':
        # The order is fixed first and contradicted afterwards.
        b, a = agree()
        rel = chain + [(a, b)] + [agree() for _ in range(m - len(chain) - 1)]
    elif kind == 'clash':
        rel = [agree() for _ in range(m)]
        cut = r.randrange(1, m)
        a, b = rel[r.randrange(cut)]
        rel[cut] = (b, a)
    else:
        # A cycle closed by its last relation.
        k = r.randint(3, n)
        rel = list(zip(perm[:k], perm[1:k])) + [(perm[k - 1], perm[0])]
    return n, rel


def cases(r):
    out = [fmt([(4, [(0, 1), (0, 2), (1, 2), (2, 3), (1, 3), (0, 1)]), (3, [(0, 1), (1, 0)]), (26, [(0, 25)])])]
    out.append(fmt([(2, [(0, 1)])]))
    out.append(fmt([(2, [(1, 0), (0, 1)]), (3, [(0, 1), (0, 2)]), (3, [(0, 1), (1, 2), (2, 0)]),
                    (3, [(2, 1), (1, 0), (0, 2)]), (4, [(0, 1), (2, 3), (1, 2), (3, 0)]),
                    (4, [(0, 1), (2, 3), (0, 2), (1, 3), (0, 3)]), (3, [(0, 1), (0, 1), (0, 1)]),
                    (4, [(0, 1), (1, 2), (2, 0), (2, 3)]), (5, [(4, 3), (1, 0), (3, 1), (0, 4), (2, 4)])]))
    kinds = ['sparse', 'chain', 'late-clash', 'clash', 'cycle']
    out.append(fmt([make(r, r.randint(3, 6), r.randint(3, 12), kinds[k % 5]) for k in range(20)]))
    out.append(fmt([make(r, r.randint(5, 12), r.randint(12, 60), kinds[k % 5]) for k in range(20)]))
    out.append(fmt([make(r, 26, r.randint(30, 400), kinds[k % 5]) for k in range(20)]))
    full = [make(r, 26, 1000, kinds[k % 4]) for k in range(18)]
    # 1000 relations that never fix the order: Z is only ever compared with A.
    quiet = [(0, 25)] * 1000
    full.append((26, quiet))
    order = r.sample(range(26), 26)
    slow = [(order[i], order[j]) for i in range(26) for j in range(i + 2, 26)]
    r.shuffle(slow)
    slow = (slow * 4)[:1000 - 25] + list(zip(order, order[1:]))
    full.append((26, slow))
    out.append(fmt(full))
    return out
