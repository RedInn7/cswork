LEVEL = '中等'
TAGS = ['图论', '最小生成树']
SAMPLES = 1
MAX_N = (3, 2000)
# DIFFERS[ch] maps a column of letters to 0 where the letter is ch and 1 elsewhere.
DIFFERS = {ch: bytes(v != ch for v in range(256)) for ch in range(97, 123)}
PLUS = [bytes(min(255, v + w) for v in range(256)) for w in range(256)]


def groups(s):
    t = s.split()
    pos, out = 0, []
    while t[pos] != '0':
        n = int(t[pos])
        out.append(t[pos + 1:pos + 1 + n])
        pos += n + 1
    return out


def size(s):
    g = groups(s)
    return len(g), max(map(len, g))


def prim(codes, add_path=False):
    # Prim on the complete graph, O(N^2), with each round done by whole-array operations: the
    # vertices still outside the tree are kept as 7 byte columns, and the distances from the new
    # tree vertex to all of them are the sum of the 7 "differs" columns read as one big number.
    cols = [bytearray(c.encode()[k] for c in codes) for k in range(7)]
    key = bytearray([255]) * len(codes)
    u = total = w = 0
    while len(key) > 1:
        mine = [col.pop(u) for col in cols]
        del key[u]
        d = sum(int.from_bytes(col.translate(DIFFERS[ch]), 'big') for col, ch in zip(cols, mine)).to_bytes(len(key), 'big')
        if add_path:
            d = d.translate(PLUS[w])
        key = bytearray(map(min, key, d))
        w = min(key)
        u = key.index(w)
        total += w
    return total


def distance(a, b):
    return sum(x != y for x, y in zip(a, b))


def answer(s, cost):
    return '\n'.join(f'The highest possible quality is 1/{cost(codes)}.' for codes in groups(s))


def solve(s):
    return answer(s, prim)


def wrong_dijkstra_update(s):
    # Updates a vertex with (distance of the new tree vertex + edge) as Dijkstra does.
    return answer(s, lambda codes: prim(codes, True))


def wrong_input_order_chain(s):
    # Derives every type from the one listed just before it.
    return answer(s, lambda codes: sum(map(distance, codes, codes[1:])))


def wrong_star(s):
    # Derives every type directly from the first one.
    return answer(s, lambda codes: sum(distance(codes[0], c) for c in codes[1:]))


def fmt(sets):
    return ''.join(f'{len(codes)}\n' + '\n'.join(codes) + '\n' for codes in sets) + '0\n'


def codes(r, n, letters, base=None, changes=7):
    # n distinct codes; with a base, each new code changes a few letters of an earlier one.
    out, seen = [], set()
    while len(out) < n:
        if base and out:
            c = list(r.choice(out))
            for _ in range(r.randint(1, changes)):
                c[r.randrange(7)] = r.choice(letters)
            c = ''.join(c)
        else:
            c = base or ''.join(r.choice(letters) for _ in range(7))
        if c not in seen:
            seen.add(c)
            out.append(c)
    r.shuffle(out)
    return out


def cases(r):
    az = 'abcdefghijklmnopqrstuvwxyz'
    out = [fmt([['aaaaaaa', 'baaaaaa', 'abaaaaa', 'aabaaaa']])]
    out.append(fmt([['aaaaaaa', 'zzzzzzz']]))
    out.append(fmt([['aaaaaaa', 'aaaaaab'], ['abcdefg', 'gfedcba', 'abcdefa']]))
    out.append(fmt([['aaaaaaa', 'bbbbaaa', 'bbaaaaa', 'bbbbbba']]))
    out.append(fmt([['bbbbbbb', 'aaaaaaa', 'bbbaaaa', 'baaaaaa', 'bbbbbaa']]))
    out.append(fmt([['aaaaaaa', 'aaaaabb', 'aaabbbb', 'abbbbbb', 'aaaaaab', 'aaaabbb', 'aabbbbb']]))
    out.append(fmt([codes(r, 5, 'ab'), codes(r, 8, 'ab'), codes(r, 12, 'abc')]))
    out.append(fmt([codes(r, 128, 'ab'), codes(r, 60, 'ab'), codes(r, 30, 'xyz')]))
    out.append(fmt([codes(r, 40, az), codes(r, 40, az, 'kkkkkkk', 2), codes(r, 100, 'abcd', 'abcdabc', 3)]))
    out.append(fmt([codes(r, 500, az), codes(r, 700, 'abc'), codes(r, 120, 'pq', 'ppppppp', 1)]))
    out.append(fmt([codes(r, 2000, az)]))
    out.append(fmt([codes(r, 2000, 'abc'), codes(r, 2000, az, 'mmmmmmm', 2), codes(r, 2000, 'abcde')]))
    out.append(fmt([codes(r, 2000, az, 'qwertyu', 1), codes(r, 2000, 'abcdefgh', 'abcdefg', 4), codes(r, 1999, az[:4])]))
    return out
