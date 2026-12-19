LEVEL = '中等'
TAGS = ['搜索', '剪枝', '状态压缩']
SAMPLES = 1
MAX_N = (18, 10 ** 8)


def read(s):
    t = list(map(int, s.split()))
    return t[0], t[1], t[2:2 + t[0]]


def solve(s):
    n, w, c = read(s)
    c.sort(reverse=True)
    low = -(-sum(c) // w)
    best = [n]
    bags = []

    def dfs(i):
        if len(bags) >= best[0]:
            return
        if i == n:
            best[0] = len(bags)
            return
        tried = set()
        for k in range(len(bags)):
            if bags[k] + c[i] <= w and bags[k] not in tried:
                tried.add(bags[k])
                bags[k] += c[i]
                dfs(i + 1)
                bags[k] -= c[i]
                if best[0] == low:
                    return
        bags.append(c[i])
        dfs(i + 1)
        bags.pop()

    dfs(0)
    return str(best[0])


def wrong_first_fit(s):
    # Greedy: heaviest first, each item into the first bag with room. Not always optimal.
    n, w, c = read(s)
    bags = []
    for x in sorted(c, reverse=True):
        for k in range(len(bags)):
            if bags[k] + x <= w:
                bags[k] += x
                break
        else:
            bags.append(x)
    return str(len(bags))


def wrong_total_weight(s):
    # Divides the total weight by the capacity, as if items could be split.
    n, w, c = read(s)
    return str(-(-sum(c) // w))


def wrong_input_order(s):
    # Fills one bag at a time in input order and never goes back to an earlier bag.
    n, w, c = read(s)
    bags, load = 1, 0
    for x in c:
        if load + x > w:
            bags, load = bags + 1, 0
        load += x
    return str(bags)


def fmt(w, c):
    return f'{len(c)} {w}\n' + '\n'.join(map(str, c)) + '\n'


def cases(r):
    out = [fmt(1996, [1, 2, 1994, 12, 29])]
    out.append(fmt(1, [1]))
    out.append(fmt(5, [5, 5, 5]))
    out.append(fmt(10, [4, 4, 3, 3, 3, 3]))
    out.append(fmt(10, [6, 6, 6, 4, 4, 4]))
    out.append(fmt(7, [3, 5, 2, 4, 1, 6]))
    out.append(fmt(100, [51] * 18))
    out.append(fmt(10 ** 8, [1] * 18))
    out.append(fmt(10 ** 8, [10 ** 8] * 18))
    for n, w in [(6, 10), (8, 12), (10, 20), (12, 30), (15, 50), (18, 100)]:
        out.append(fmt(w, [r.randint(1, w) for _ in range(n)]))
    # Six bags filled exactly by three items each, shuffled.
    for w in (10 ** 8, 99999989):
        c = []
        for _ in range(6):
            a = r.randint(w // 5, w // 3)
            b = r.randint(w // 5, w // 3)
            c += [a, b, w - a - b]
        r.shuffle(c)
        out.append(fmt(w, c))
    # Weights between a quarter and a half of the capacity.
    for _ in range(3):
        w = 10 ** 8
        out.append(fmt(w, [r.randint(w // 4, w // 2) for _ in range(18)]))
    out.append(fmt(10 ** 8, [r.randint(1, 10 ** 8) for _ in range(18)]))
    out.append(fmt(1000, [r.randint(150, 400) for _ in range(18)]))
    out.append(fmt(100, [r.randint(20, 45) for _ in range(18)]))
    return out
