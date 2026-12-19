LEVEL = '简单'
TAGS = ['数组', '模拟']
SAMPLES = 1
MAX_N = 100


def grid(s):
    t = s.split()
    n = int(t[0])
    return [t[1 + i * n:1 + (i + 1) * n] for i in range(n)]


def solve(s):
    wins = [row.count('3') for row in grid(s)]
    return str(wins.index(max(wins)) + 1)


def wrong_last_tie(s):
    # Uses >= while scanning, so a tie goes to the largest number instead of the smallest.
    best, who = -1, 0
    for i, row in enumerate(grid(s)):
        if row.count('3') >= best:
            best, who = row.count('3'), i + 1
    return str(who)


def wrong_count_games(s):
    # Adds up games won instead of counting matches won.
    total = [sum(map(int, row)) for row in grid(s)]
    return str(total.index(max(total)) + 1)


def fmt(g):
    return f'{len(g)}\n' + '\n'.join(' '.join(map(str, row)) for row in g) + '\n'


def league(n, beats, lose):
    g = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            w, l = (i, j) if beats(i, j) else (j, i)
            g[w][l], g[l][w] = 3, lose(w, l)
    return g


def cases(r):
    rand = lambda i, j: r.random() < 0.5
    any_loss = lambda w, l: r.randint(0, 2)
    out = [fmt([[0, 0, 3, 2], [3, 0, 3, 1], [2, 2, 0, 2], [3, 3, 3, 0]])]
    out.append(fmt([[0, 3], [1, 0]]))
    out.append(fmt([[0, 2], [3, 0]]))
    # Three players beating each other in a circle: everyone has one win.
    out.append(fmt([[0, 3, 1], [0, 0, 3], [3, 2, 0]]))
    # Player 2 wins one match but collects the most games.
    out.append(fmt([[0, 0, 3, 3], [3, 0, 2, 2], [0, 3, 0, 3], [0, 3, 0, 0]]))
    for n in (5, 8, 20, 50):
        out.append(fmt(league(n, rand, any_loss)))
    # The lower number always wins, narrowly or clearly.
    out.append(fmt(league(100, lambda i, j: True, lambda w, l: 2)))
    out.append(fmt(league(100, lambda i, j: False, lambda w, l: 0)))
    # Regular tournament on 99 players: all tie on 49 wins.
    out.append(fmt(league(99, lambda i, j: (j - i) % 99 <= 49, any_loss)))
    out.append(fmt(league(100, lambda i, j: (j - i) % 100 <= 49, any_loss)))
    for _ in range(3):
        out.append(fmt(league(100, rand, any_loss)))
    return out
