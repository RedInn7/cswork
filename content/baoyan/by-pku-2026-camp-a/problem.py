LEVEL = '简单'
TAGS = ['数学', '枚举']
SAMPLES = 1
MAX_N = 99


def digit_sum(v):
    return v // 10 + v % 10


def solve(s):
    n = int(s)
    return '\n'.join(str(v) for v in range(10, n + 1) if v % digit_sum(v) == 0)


def wrong_excludes_n(s):
    # Stops one short: n itself is never tested.
    n = int(s)
    return '\n'.join(str(v) for v in range(10, n) if v % digit_sum(v) == 0)


def wrong_swapped(s):
    # Divides the digit sum by the number, so no number ever passes.
    n = int(s)
    return '\n'.join(str(v) for v in range(10, n + 1) if digit_sum(v) % v == 0)


def wrong_starts_at_one(s):
    # Lists the one-digit numbers as well.
    n = int(s)
    return '\n'.join(str(v) for v in range(1, n + 1) if v % sum(map(int, str(v))) == 0)


def cases(r):
    return [f'{n}\n' for n in [47, 10, 11, 12, 18, 19, 20, 21, 36, 50, 63, 72, 81, 89, 90, 98, 99] + r.sample(range(22, 98), 6)]
