from itertools import groupby

LEVEL = '简单'
TAGS = ['字符串', '模拟']
SAMPLES = 1
MAX_N = 1000


def size(s):
    return len(s.strip())


def encode(text):
    return ''.join(f'({ch},{len(list(run))})' for ch, run in groupby(text))


def solve(s):
    return encode(s.strip().lower())


def wrong_case_sensitive(s):
    # Splits into blocks before lowercasing, so "aA" becomes two blocks.
    return ''.join(f'({ch.lower()},{len(list(run))})' for ch, run in groupby(s.strip()))


def wrong_drops_last_run(s):
    # Prints a block only when the character changes and never flushes the final block.
    text = s.strip().lower()
    out, count = [], 1
    for k in range(1, len(text)):
        if text[k] == text[k - 1]:
            count += 1
        else:
            out.append(f'({text[k - 1]},{count})')
            count = 1
    return ''.join(out)


def wrong_total_counts(s):
    # Counts every occurrence of a letter instead of consecutive blocks.
    text = s.strip().lower()
    return ''.join(f'({ch},{text.count(ch)})' for ch in dict.fromkeys(text))


def cases(r):
    out = ['aAABBbBCCCaaaaa', 'a', 'Z', 'aA', 'ab', 'abcABC', 'aaabbbbcbb', 'AbBa', 'zzzzzzzzzzZ', 'x' * 1000, 'qQ' * 500, 'aB' * 500]
    for n, letters in [(20, 'aAbB'), (200, 'aAbBcC'), (1000, 'aA'), (1000, 'abAB'), (1000, 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'), (999, 'xyzXYZ')]:
        out.append(''.join(r.choice(letters) for _ in range(n)))
    out.append(''.join(r.choice('mM') * r.randint(1, 120) + r.choice('nN') * r.randint(1, 12) for _ in range(40))[:1000])
    return out
