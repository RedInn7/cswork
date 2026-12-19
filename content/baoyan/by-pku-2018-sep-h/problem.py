LEVEL = '中等'
TAGS = ['图', '深度优先搜索', '连通性']
SAMPLES = 1
MAX_N = (50, 100)


def course(s):
    # out[v] lists the junctions reachable by one street from v; the finish is len(out) - 1.
    out = []
    for line in s.split('\n'):
        nums = list(map(int, line.split()))
        if not nums:
            continue
        if nums[0] == -1:
            break
        out.append(nums[:-1])
    return out + [[]]


def size(s):
    out = course(s)
    return len(out), sum(map(len, out))


def reach(out, start, banned=-1):
    seen = {start}
    todo = [start]
    while todo:
        v = todo.pop()
        if v == banned:
            continue
        for w in out[v]:
            if w not in seen:
                seen.add(w)
                todo.append(w)
    return seen


def line(points):
    return ' '.join(map(str, [len(points)] + points))


def solve(s):
    out = course(s)
    last = len(out) - 1
    must, split = [], []
    for v in range(1, last):
        before = reach(out, 0, v)
        if last in before:
            continue
        must.append(v)
        after = set(w for u in reach(out, v) for w in out[u])
        if not (before - {v}) & (after - {v}):
            split.append(v)
    return line(must) + '\n' + line(split)


def wrong_same_answer(s):
    # Reports every unavoidable junction as a splitting junction.
    out = course(s)
    last = len(out) - 1
    must = [v for v in range(1, last) if last not in reach(out, 0, v)]
    return line(must) + '\n' + line(must)


def wrong_by_label(s):
    # Believes the numbering runs forward: S splits when no street goes from a number above S to one below S.
    out = course(s)
    last = len(out) - 1
    must = [v for v in range(1, last) if last not in reach(out, 0, v)]
    split = [v for v in must if not any(u > v > w for u in range(len(out)) for w in out[u])]
    return line(must) + '\n' + line(split)


def wrong_direct_streets(s):
    # Only checks the streets leaving S itself, not everything reachable after S.
    out = course(s)
    last = len(out) - 1
    must, split = [], []
    for v in range(1, last):
        before = reach(out, 0, v)
        if last in before:
            continue
        must.append(v)
        if not (before - {v}) & set(out[v]):
            split.append(v)
    return line(must) + '\n' + line(split)


def fmt(out):
    return ''.join(' '.join(map(str, row + [-2])) + '\n' for row in out[:-1]) + '-1\n'


def cases(r):
    def blob(k, extra):
        # A well-formed course on local junctions 0..k-1 (start 0, finish k-1), as a set of streets.
        streets = set()
        if k == 1:
            return streets
        inner = list(range(1, k - 1))
        r.shuffle(inner)
        order = [0] + inner
        for pos in range(1, len(order)):
            streets.add((order[r.randrange(pos)], order[pos]))
        for pos, v in enumerate(order):
            streets.add((v, r.choice(order[pos + 1:] + [k - 1])))
        for _ in range(extra):
            a, b = r.randrange(k - 1), r.randrange(k)
            if b:
                streets.add((a, b))
        return streets

    def chain(sizes, extra, back, shuffle=True, budget=100):
        # Blobs glued end to start; `back` streets jump from a later blob into an earlier one.
        streets, base, spans = set(), 0, []
        for k in sizes:
            streets |= {(a + base, b + base) for a, b in blob(k, extra)}
            spans.append((base, base + k - 1))
            base += k - 1
        total = base + 1
        for _ in range(back):
            i, j = sorted(r.sample(range(len(spans)), 2)) if len(spans) > 1 else (0, 0)
            a = r.randint(spans[j][0], min(spans[j][1], total - 2))
            b = r.randint(max(1, spans[i][0]), spans[i][1])
            streets.add((a, b))
        label = list(range(1, total - 1))
        if shuffle:
            r.shuffle(label)
        label = [0] + label + [total - 1]
        out = [[] for _ in range(total)]
        for a, b in sorted(streets):
            out[label[a]].append(label[b])
        for row in out:
            r.shuffle(row)
        while sum(map(len, out)) > budget:
            # Drop a street whose removal keeps the course well-formed.
            v = r.randrange(total - 1)
            if len(out[v]) > 1:
                w = out[v].pop(r.randrange(len(out[v])))
                rev = [[u for u in range(total) if x in out[u]] for x in range(total)]
                if len(reach(out, 0)) < total or len(reach(rev, total - 1)) < total:
                    out[v].append(w)
        return fmt(out)

    out = [fmt([[1, 2], [3], [3], [5, 4], [6, 4], [6], [7, 8], [9], [5, 9], []])]
    out += [fmt([[1], []]), fmt([[1], [2], []]), fmt([[1, 2], [2], []]), fmt([[0, 1], [1, 2], [2, 3], []]),
            fmt([[1], [2], [1, 3], []]), fmt([[1], [2], [3], [2, 4], []]), fmt([[2], [3], [1], []]),
            fmt([[3], [4], [1], [2], []]), fmt([[1], [2, 1], [3], [4, 2], []])]
    out += [chain([r.randint(1, 4) for _ in range(r.randint(1, 4))] + [2], r.randint(0, 2), 0) for _ in range(4)]
    out += [chain([r.randint(2, 4) for _ in range(r.randint(2, 4))], r.randint(0, 2), 1) for _ in range(4)]
    out += [chain([r.randint(2, 6) for _ in range(r.randint(3, 6))], 2, r.randint(0, 3)) for _ in range(4)]
    out.append(fmt([[k + 1] for k in range(49)] + [[]]))
    out.append(chain([2] * 49, 0, 0))
    out.append(chain([2] * 49, 0, 5))
    out.append(chain([8] * 7, 12, 0))
    out.append(chain([8] * 7, 12, 2))
    out.append(chain([5, 2, 9, 3, 3, 12, 2, 6, 7, 8], 9, 3))
    out.append(chain([50], 80, 0))
    out.append(chain([3] * 24 + [2], 3, 6))
    return out
