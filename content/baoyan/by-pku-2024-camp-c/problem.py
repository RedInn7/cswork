from fractions import Fraction

LEVEL = '中等'
TAGS = ['搜索', '回溯', '枚举']
SAMPLES = 1
MAX_N = 1000


def groups(s):
    rows = [tuple(map(int, line.split())) for line in s.split('\n') if line.strip()]
    return rows[:rows.index((0, 0, 0, 0))]


def size(s):
    return len(groups(s))


def reachable(nums, combine):
    if len(nums) == 1:
        return nums[0] == 24
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            rest = nums[:i] + nums[i + 1:j] + nums[j + 1:]
            if any(reachable(rest + (v,), combine) for v in combine(nums[i], nums[j])):
                return True
    return False


def every(a, b):
    out = [a + b, a - b, b - a, a * b]
    if b:
        out.append(a / b)
    if a:
        out.append(b / a)
    return out


def run(s, combine):
    memo = {}
    out = []
    for g in groups(s):
        key = tuple(sorted(g))
        if key not in memo:
            memo[key] = reachable(tuple(map(Fraction, key)), combine)
        out.append('YES' if memo[key] else 'NO')
    return '\n'.join(out)


def solve(s):
    return run(s, every)


def wrong_whole_division(s):
    # Uses integer arithmetic: a division is allowed only when it leaves no remainder.
    def combine(a, b):
        out = [a + b, a - b, b - a, a * b]
        if b and a % b == 0:
            out.append(a / b)
        if a and b % a == 0:
            out.append(b / a)
        return out

    return run(s, combine)


def wrong_one_way(s):
    # Tries a - b and a / b but never b - a or b / a for the pair it picked.
    def combine(a, b):
        return [a + b, a - b, a * b] + ([a / b] if b else [])

    return run(s, combine)


def wrong_chain_only(s):
    # Always folds the next number into one running value, so (a ? b) ? (c ? d) is never tried.
    def chain(value, rest):
        if not rest:
            return value == 24
        for i in range(len(rest)):
            if any(chain(v, rest[:i] + rest[i + 1:]) for v in every(value, rest[i])):
                return True
        return False

    out = []
    for g in groups(s):
        nums = tuple(map(Fraction, g))
        out.append('YES' if any(chain(nums[i], nums[:i] + nums[i + 1:]) for i in range(4)) else 'NO')
    return '\n'.join(out)


def fmt(rows):
    return ''.join(' '.join(map(str, row)) + '\n' for row in rows) + '0 0 0 0\n'


def cases(r):
    multisets = [(a, b, c, d) for a in range(1, 10) for b in range(a, 10) for c in range(b, 10) for d in range(c, 10)]
    shuffled = []
    for m in multisets:
        m = list(m)
        r.shuffle(m)
        shuffled.append(tuple(m))
    r.shuffle(shuffled)
    out = [fmt([(5, 5, 5, 1), (1, 1, 4, 2)])]
    out += [fmt([(3, 3, 8, 8)]), fmt([(1, 1, 1, 1), (9, 9, 9, 9), (6, 6, 6, 6), (4, 7, 4, 7), (1, 3, 4, 6), (1, 5, 5, 5)])]
    out += [fmt(shuffled[k:k + 99]) for k in range(0, 495, 99)]
    out.append(fmt([tuple(r.randint(1, 9) for _ in range(4)) for _ in range(1000)]))
    return out
