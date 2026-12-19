LEVEL = '简单'
TAGS = ['动态规划', '递推']
SAMPLES = 1
MAX_N = 20


def solve(s):
    n = int(s)
    # up[i]: walks of i steps ending with a north step (or empty); side[i]: ending with east or west.
    up, side = 1, 0
    for _ in range(n):
        up, side = up + side, 2 * up + side
    return str(up + side)


def wrong_three_pow(s):
    # Three choices at every step, forgetting that a walk cannot turn straight back.
    return str(3 ** int(s))


def wrong_double_plus_one(s):
    # Guesses f(n) = 2 f(n-1) + 1 from the first two values 3 and 7.
    f = 1
    for _ in range(int(s)):
        f = 2 * f + 1
    return str(f)


def wrong_base(s):
    # Right recurrence f(n) = 2 f(n-1) + f(n-2), but starts it from f(0) = 0.
    a, b = 0, 3
    for _ in range(int(s) - 1):
        a, b = b, 2 * b + a
    return str(b)


def cases(r):
    return ['2\n'] + [f'{n}\n' for n in range(1, 21) if n != 2]
