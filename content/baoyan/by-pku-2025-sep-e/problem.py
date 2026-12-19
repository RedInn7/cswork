LEVEL = '困难'
TAGS = ['动态规划', '区间 DP']
SAMPLES = 1
MAX_N = (5, 200)


def groups(s):
    t = s.split()
    pos, out = 1, []
    for _ in range(int(t[0])):
        n = int(t[pos])
        out.append(t[pos + 1:pos + 1 + n])
        pos += n + 1
    return out


def size(s):
    g = groups(s)
    return len(g), max(map(len, g))


def fewest(a):
    a = [x for k, x in enumerate(a) if k == 0 or x != a[k - 1]]
    m = len(a)
    same = [[k for k in range(j) if a[k] == a[j]] for j in range(m)]
    # col[j][i]: fewest cuts that clear a[i..j]; col[j][j + 1] = 0 for the empty range.
    col = [[0] * (m + 2) for _ in range(m)]
    for j in range(m):
        cj, prev = col[j], col[j - 1] if j else None
        for i in range(j, -1, -1):
            best = (prev[i] if i < j else 0) + 1
            for k in same[j]:
                if k >= i:
                    v = col[k][i] + prev[k + 1]
                    if v < best:
                        best = v
            cj[i] = best
    return col[m - 1][0]


def answer(s, f):
    return '\n'.join(f'Case {k}: {f(a)}' for k, a in enumerate(groups(s), 1))


def solve(s):
    return answer(s, fewest)


def wrong_count_runs(s):
    # Counts the runs of the original sequence and never joins two runs.
    return answer(s, lambda a: sum(k == 0 or x != a[k - 1] for k, x in enumerate(a)))


def wrong_greedy(s):
    # Greedy: whenever cutting a run would bring two equal neighbours together, cut it; else cut the first run.
    def f(a):
        a = [x for k, x in enumerate(a) if k == 0 or x != a[k - 1]]
        cuts = 0
        while a:
            for k in range(1, len(a) - 1):
                if a[k - 1] == a[k + 1]:
                    del a[k:k + 2]
                    break
            else:
                del a[0]
            cuts += 1
        return cuts
    return answer(s, f)


def wrong_ends_only(s):
    # Interval DP that only joins the two ends of a range, or splits the range in two.
    def f(a):
        a = [x for k, x in enumerate(a) if k == 0 or x != a[k - 1]]
        m = len(a)
        dp = [[0] * (m + 1) for _ in range(m + 1)]
        for i in range(m - 1, -1, -1):
            dp[i][i] = 1
            for j in range(i + 1, m):
                best = min(dp[i][k] + dp[k + 1][j] for k in range(i, j))
                if a[i] == a[j]:
                    best = min(best, dp[i + 1][j - 1] + 1)
                dp[i][j] = best
        return dp[0][m - 1]
    return answer(s, f)


def fmt(g):
    return f'{len(g)}\n' + ''.join(f'{len(a)}\n{" ".join(map(str, a))}\n' for a in g)


def cases(r):
    seq = lambda n, top: [r.randint(1, top) for _ in range(n)]
    out = [fmt([[2, 8, 9, 7, 7, 6, 9, 4], [2, 8, 9, 7, 7, 6, 9, 4, 4, 2, 8, 4, 2, 7, 6, 9]])]
    out.append(fmt([[5]]))
    out.append(fmt([[3, 3, 3], [1, 2], [1, 2, 1], [1, 2, 3, 1], [1, 2, 1, 2, 1]]))
    out.append(fmt([[1, 2, 3, 2, 1], [1, 2, 1, 3, 1], [1, 2, 3, 1, 2, 3], [2, 1, 3, 1, 2, 1, 3, 1, 2]]))
    out.append(fmt([[10 ** 9, 1, 10 ** 9], [7] * 200]))
    for n, top in [(8, 2), (10, 3), (12, 3), (15, 4), (30, 3), (60, 5)]:
        out.append(fmt([seq(n, top) for _ in range(5)]))
    out.append(fmt([[1 + k % 2 for k in range(200)], [1 + k % 3 for k in range(200)], seq(200, 2), seq(200, 3), seq(200, 4)]))
    out.append(fmt([seq(200, 3), seq(200, 6), seq(200, 15), seq(200, 60), list(range(1, 201))]))
    out.append(fmt([seq(200, 2) for _ in range(5)]))
    out.append(fmt([[r.choice((1, 10 ** 9, 999999999, 2)) for _ in range(200)], list(range(1, 101)) + list(range(100, 0, -1))]))
    return out
