LEVEL = '简单'
TAGS = ['字符串', '模拟']
SAMPLES = 1
MAX_N = 200

UPPER = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'


def size(s):
    return len(s.strip('\n'))


def solve(s):
    return ''.join(UPPER[(UPPER.index(c) - 5) % 26] if c in UPPER else c for c in s.strip('\n'))


def wrong_shifts_forward(s):
    # Applies the encryption once more instead of undoing it.
    return ''.join(UPPER[(UPPER.index(c) + 5) % 26] if c in UPPER else c for c in s.strip('\n'))


def wrong_no_wrap(s):
    # Subtracts 5 from the character code and lets A to E fall off the alphabet.
    return ''.join(chr(ord(c) - 5) if c in UPPER else c for c in s.strip('\n'))


def wrong_first_word(s):
    # Reads up to the first space only.
    return solve(s.split(' ')[0])


def encrypt(text):
    return ''.join(UPPER[(UPPER.index(c) + 5) % 26] if c in UPPER else c for c in text)


def cases(r):
    out = ['NS BFW, JAJSYX TK NRUTWYFSHJ FWJ YMJ WJXZQY TK YWNANFQ HFZXJX']
    out += ['A', 'F', 'E', '7', 'ABCDE', UPPER, 'F G H', '2018-09-25!', 'KNAJ  XUFHJX',
            encrypt('THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG.'), 'A' * 200]
    words = ['VEX', 'ZEBRA', 'WAX', 'YEW', 'QUIZ', 'JAZZ', 'EXAM', 'CODE', 'A', 'I', 'BY', 'DAY', 'X2', 'NO.7']
    for target in (40, 120, 200):
        text = r.choice(words)
        while True:
            more = text + r.choice([' ', ' ', ', ', '; ', '-']) + r.choice(words)
            if len(more) > target:
                break
            text = more
        out.append(encrypt(text))
    out.append(''.join(r.choice(UPPER) for _ in range(200)))
    out.append(''.join(r.choice(UPPER + '0123456789.,!?') for _ in range(200)))
    return out
