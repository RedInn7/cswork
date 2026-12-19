import re

LEVEL = '中等'
TAGS = ['栈', '字符串', '递归']
SAMPLES = 2
MAX_N = (500, 1500)


def decode(text, digits=True):
    stack, cur, k = [], [], 0
    for ch in text:
        if ch.isdigit():
            k = k * 10 + int(ch) if digits else int(ch)
        elif ch == '[':
            stack.append((cur, k))
            cur, k = [], 0
        elif ch == ']':
            outer, times = stack.pop()
            outer.append(''.join(cur) * times)
            cur = outer
        else:
            cur.append(ch)
    return ''.join(cur)


def size(s):
    return len(s.strip()), len(decode(s.strip()))


def solve(s):
    return decode(s.strip())


def wrong_one_digit(s):
    # Reads the repeat count as a single digit, so 12[a] repeats twice.
    return decode(s.strip(), digits=False)


def wrong_two_levels(s):
    # Expands innermost groups in two passes only, enough for the samples but not for deeper nesting.
    text = s.strip()
    for _ in range(2):
        text = re.sub(r'(\d+)\[([a-z]*)\]', lambda m: m.group(2) * int(m.group(1)), text)
    return text


def piece(r, depth, room):
    # A random encoded piece whose decoded length stays within room (room >= 1).
    if depth == 0 or room < 2 or r.random() < 0.4:
        return ''.join(r.choice('abcxyz') for _ in range(r.randint(1, min(3, room))))
    k = r.randint(1, min(19, room))
    inner = body(r, depth - 1, room // k)
    return f'{k}[{inner}]'


def body(r, depth, room):
    parts, used = [], 0
    for _ in range(r.randint(1, 3)):
        if used >= room:
            break
        part = piece(r, depth, room - used)
        parts.append(part)
        used += len(decode(part))
    return ''.join(parts)


def cases(r):
    out = ['3[abc]1[o]2[n]', '3[a2[c]]']
    out += ['a', '1[z]', 'ab2[c]d', '12[a]', '19[ab]c', '10[a]11[b]', '2[a2[b]c]3[d]', '2[3[4[5[6[a]]]]]',
            '2[2[2[2[2[2[2[2[ab]]]]]]]]', '15[10[abcdefghij]]', '19[19[4[a]]]x']
    for depth, room in [(1, 20), (2, 60), (3, 200), (4, 800), (5, 1500), (6, 1500), (3, 1500)]:
        text = body(r, depth, room)
        while len(text) < 400 and len(decode(text)) < room - 20:
            more = body(r, depth, room - len(decode(text)))
            if len(text) + len(more) > 500:
                break
            text += more
        out.append(text)
    # Many short groups: a long encoded string whose decoded form is still within the limit.
    text = ''
    while True:
        more = piece(r, 2, 8)
        if len(text) + len(more) > 500 or len(decode(text + more)) > 1500:
            break
        text += more
    out.append(text)
    out.append(''.join(r.choice('abcdefghijklmnopqrstuvwxyz') for _ in range(500)))
    out.append('1[' * 166 + 'pq' + ']' * 166)
    out.append('2[' * 10 + 'a' + ']' * 10 + ''.join(r.choice('uvw') for _ in range(469)))
    return [text + '\n' for text in out]
