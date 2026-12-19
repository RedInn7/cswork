LEVEL = '简单'
TAGS = ['模拟', '数学']
SAMPLES = 1
MAX_N = 10000


def solve(s):
    days, total, rate = int(s), 0, 1
    while days > 0:
        span = min(rate, days)
        total += span * rate
        days -= span
        rate += 1
    return str(total)


def wrong_drops_unfinished_stage(s):
    # Only pays the stages that are complete and forgets the days of the last, unfinished one.
    days, total, rate = int(s), 0, 1
    while days >= rate:
        total += rate * rate
        days -= rate
        rate += 1
    return str(total)


def wrong_stale_rate(s):
    # Pays the leftover days at the rate of the stage that has just ended.
    days, total, rate = int(s), 0, 1
    while days >= rate:
        total += rate * rate
        days -= rate
        rate += 1
    return str(total + days * (rate - 1))


def cases(r):
    days = [6, 1, 2, 3, 4, 7, 10, 11, 55, 56, 100, 1000, 5050, 5051, 9870, 9871, 9999, 10000]
    days += [r.randint(12, 10000) for _ in range(6)]
    return [f'{d}\n' for d in days]
