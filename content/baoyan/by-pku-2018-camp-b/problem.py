LEVEL = '简单'
TAGS = ['字符串', '回文', '枚举']
SAMPLES = 1
MAX_N = (19, 100)


def size(s):
    words = s.split()[1:]
    return len(words), max(map(len, words))


def spans(w):
    # Every maximal palindrome as (length, start), one per centre.
    n = len(w)
    for c in range(2 * n - 1):
        lo, hi = c // 2, (c + 1) // 2
        while lo >= 0 and hi < n and w[lo] == w[hi]:
            lo, hi = lo - 1, hi + 1
        yield hi - lo - 1, lo + 1


def solve(s):
    out = []
    for w in s.split()[1:]:
        length, start = max(spans(w), key=lambda p: (p[0], -p[1]))
        out.append(w[start:start + length])
    return '\n'.join(out)


def wrong_last_of_equal(s):
    # Updates on >=, so among equally long palindromes the last one wins.
    out = []
    for w in s.split()[1:]:
        best = (0, 0)
        for length, start in spans(w):
            if length >= best[0]:
                best = (length, start)
        out.append(w[best[1]:best[1] + best[0]])
    return '\n'.join(out)


def wrong_odd_only(s):
    # Expands only around single characters and misses even-length palindromes.
    out = []
    for w in s.split()[1:]:
        best = (0, 0)
        for k, (length, start) in enumerate(spans(w)):
            if k % 2 == 0 and length > best[0]:
                best = (length, start)
        out.append(w[best[1]:best[1] + best[0]])
    return '\n'.join(out)


def fmt(words):
    return f'{len(words)}\n' + '\n'.join(words) + '\n'


def cases(r):
    def rand(n, alphabet):
        return ''.join(r.choice(alphabet) for _ in range(n))

    out = [fmt(['ab', 'babadec', 'scdedcd'])]
    out.append(fmt(['a', 'aa', 'ab', 'abba', 'abcba', 'Aa', 'aAa', '1221x', 'xyzzyxw']))
    out.append(fmt(['abacdfgdcaba', 'aabb', 'abbcc', 'xaayzz', 'abcd', 'aabcb', 'bcbaa', 'cbcaa', 'aacbc']))
    out.append(fmt(['a' * 100, 'ab' * 50, 'a' * 50 + 'b' * 50, 'a' * 49 + 'b' + 'a' * 50]))
    out.append(fmt([rand(r.randint(1, 12), 'ab') for _ in range(19)]))
    out.append(fmt([rand(r.randint(1, 30), 'abc') for _ in range(19)]))
    out.append(fmt([rand(100, 'ab') for _ in range(19)]))
    out.append(fmt([rand(100, 'abc') for _ in range(19)]))
    out.append(fmt([rand(100, 'aAbB01') for _ in range(19)]))
    half = [rand(50, 'abcdefgh') for _ in range(19)]
    out.append(fmt([h + h[::-1] for h in half]))
    out.append(fmt([rand(100, 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789') for _ in range(19)]))
    out.append(fmt([rand(r.randint(1, 100), 'ab') for _ in range(19)]))
    return out
