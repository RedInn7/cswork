LEVEL = '简单'
TAGS = ['模拟', '日期']
SAMPLES = 1
MAX_N = 3000

DAYS = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]


def size(s):
    return int(s.split()[3])


def leap(y):
    return y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)


def ordinal(y, m, d, is_leap=leap):
    # Days from 1 January of year 1 to this date.
    days = sum(366 if is_leap(k) else 365 for k in range(1, y))
    days += sum(DAYS[:m - 1]) + (1 if m > 2 and is_leap(y) else 0)
    return days + d


def solve(s):
    t = list(map(int, s.split()))
    return str(ordinal(*t[3:6]) - ordinal(*t[:3]))


def wrong_every_fourth_year(s):
    # Treats every year divisible by 4 as a leap year.
    t = list(map(int, s.split()))
    rule = lambda y: y % 4 == 0
    return str(ordinal(*t[3:6], rule) - ordinal(*t[:3], rule))


def wrong_no_400_rule(s):
    # Drops century years but forgets that multiples of 400 stay leap years.
    t = list(map(int, s.split()))
    rule = lambda y: y % 4 == 0 and y % 100 != 0
    return str(ordinal(*t[3:6], rule) - ordinal(*t[:3], rule))


def wrong_leap_day_all_year(s):
    # Adds the leap day of the current year even in January and February.
    def count(y, m, d):
        return sum(366 if leap(k) else 365 for k in range(1, y)) + sum(DAYS[:m - 1]) + leap(y) + d
    t = list(map(int, s.split()))
    return str(count(*t[3:6]) - count(*t[:3]))


def date(r, lo, hi):
    y, m = r.randint(lo, hi), r.randint(1, 12)
    return y, m, r.randint(1, DAYS[m - 1] + (1 if m == 2 and leap(y) else 0))


def cases(r):
    pairs = [
        ((2008, 1, 1), (2009, 1, 1)),
        ((2010, 1, 1), (2010, 1, 3)),
        ((1999, 12, 31), (1999, 12, 31)),
        ((2000, 2, 28), (2000, 3, 1)),
        ((1900, 2, 28), (1900, 3, 1)),
        ((2100, 1, 1), (2100, 12, 31)),
        ((2004, 2, 29), (2008, 2, 29)),
        ((2012, 1, 15), (2012, 2, 20)),
        ((2011, 12, 31), (2012, 1, 1)),
        ((1, 1, 1), (3000, 12, 31)),
        ((1, 1, 1), (1, 1, 2)),
        ((1600, 3, 1), (2400, 2, 29)),
        ((2999, 12, 31), (3000, 1, 1)),
    ]
    for lo, hi in [(1, 3000)] * 6 + [(1996, 2004)] * 4 + [(1896, 1904)] * 3:
        pairs.append(tuple(sorted([date(r, lo, hi), date(r, lo, hi)])))
    return [f'{a[0]} {a[1]} {a[2]}\n{b[0]} {b[1]} {b[2]}\n' for a, b in pairs]
