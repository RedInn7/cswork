LEVEL = '简单'
TAGS = ['模拟', '数学']
SAMPLES = 1
MAX_N = 1000
HAAB = 'pop no zip zotz tzec xul yoxkin mol chen yax zac ceh mac kankin muan pax koyab cumhu uayet'.split()
TZOLKIN = 'imix ik akbal kan chicchan cimi manik lamat muluk ok chuen eb ben ix mem cib caban eznab canac ahau'.split()


def days(s):
    t = s.split()
    return [int(t[k].rstrip('.')) + 20 * HAAB.index(t[k + 1]) + 365 * int(t[k + 2]) for k in range(1, 1 + 3 * int(t[0]), 3)]


def show(rows):
    return '\n'.join([str(len(rows))] + rows)


def solve(s):
    return show([f'{d % 13 + 1} {TZOLKIN[d % 20]} {d // 260}' for d in days(s)])


def wrong_zero_for_thirteen(s):
    # Shifts before taking the remainder, so the number 13 comes out as 0.
    return show([f'{(d + 1) % 13} {TZOLKIN[d % 20]} {d // 260}' for d in days(s)])


def wrong_year_rolls_early(s):
    # Counts days from 1, so the last day of a Tzolkin year lands in the next year.
    return show([f'{d % 13 + 1} {TZOLKIN[d % 20]} {(d + 1) // 260}' for d in days(s)])


def wrong_no_count(s):
    # Leaves out the first line with the number of dates.
    return '\n'.join(solve(s).split('\n')[1:])


def haab(d):
    year, rest = divmod(d, 365)
    return f'{rest % 20}. {HAAB[rest // 20]} {year}'


def fmt(ds):
    return f'{len(ds)}\n' + ''.join(haab(d) + '\n' for d in ds)


def cases(r):
    last = 5000 * 365 - 1
    out = [fmt([210, 0, 1995 * 365 + 210])]
    out += [fmt(ds) for ds in ([0], [last], [259], [260], [12], [13], [19, 20], [364, 365], [360, 359], [259, 260, 519, 520])]
    out.append(fmt(list(range(365))))
    out.append(fmt(list(range(365, 1000))))
    out.append(fmt([4999 * 365 + k for k in range(365)]))
    out.append(fmt([260 * k - 1 for k in range(1, 1001)]))
    out.append(fmt([260 * k for k in range(1000)]))
    for n in (5, 50, 1000, 1000):
        out.append(fmt([r.randint(0, last) for _ in range(n)]))
    out.append(fmt([last - k for k in range(1000)]))
    return out
