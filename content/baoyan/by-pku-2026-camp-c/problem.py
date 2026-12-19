import re

LEVEL = '简单'
TAGS = ['字符串', '排序']
SAMPLES = 1
MAX_N = 300


def size(s):
    return len(s.rstrip('\n'))


def numbers(s):
    return re.findall(r'[0-9]+', s)


def solve(s):
    return ','.join(map(str, sorted(map(int, numbers(s))))) or '0'


def wrong_string_order(s):
    # Sorts the digit strings, so 11101 comes before 9.
    return ','.join(sorted(str(int(x)) for x in numbers(s))) or '0'


def wrong_keeps_leading_zeros(s):
    # Prints each run as written: 09 stays 09.
    return ','.join(sorted(numbers(s), key=int)) or '0'


def wrong_no_digits(s):
    # Prints nothing when there is no number.
    return ','.join(map(str, sorted(map(int, numbers(s)))))


def wrong_drops_duplicates(s):
    return ','.join(map(str, sorted(set(map(int, numbers(s)))))) or '0'


def cases(r):
    marks = [chr(c) for c in range(33, 127) if not chr(c).isdigit()]

    def text(length, digit_share, longest):
        out = ''
        while len(out) < length:
            if r.random() < digit_share:
                out += str(r.randint(0, 10 ** r.randint(1, longest) - 1))
            else:
                out += ''.join(r.choices(marks, k=r.randint(1, 4)))
            if out[-1].isdigit():
                out += r.choice(marks)
        return out[:length]

    out = ['*1234.345#6781ad9jk81-11101?aght88ir09kp']
    out += ['abc', '7', '0', 'x000y', '12a12b3', '1000000000', 'a-5,b+-17', '9,10,8', '3.14', '100a99b100', '?!' * 150]
    out += [text(n, share, longest) for n, share, longest in [(20, 0.5, 2), (80, 0.5, 4), (300, 0.3, 9), (300, 0.6, 3), (300, 0.5, 9)]]
    out.append('0' * 288 + '5x1000000000')
    out.append(','.join(['1000000000', '999999999'] * 13) + ';0000000007')
    out.append(('9a10b' * 60)[:300])
    return out
