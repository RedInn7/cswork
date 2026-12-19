LEVEL = '简单'
TAGS = ['队列', '排序', '模拟']
SAMPLES = 1
MAX_N = 100


def cards(s):
    n, *c = s.split()
    return c[:int(n)]


def run(c, second_from_input=False, tidy=False, glue=''):
    ranks = {k: [x for x in c if x[1] == k] for k in '123456789'}
    middle = c if second_from_input else [x for k in '123456789' for x in ranks[k]]
    suits = {k: [x for x in middle if x[0] == k] for k in 'ABCD'}
    if tidy:
        ranks = {k: sorted(v) for k, v in ranks.items()}
    lines = [f'Queue{k}:{glue}{" ".join(v)}' for k, v in list(ranks.items()) + list(suits.items())]
    return '\n'.join(lines + [' '.join(x for k in 'ABCD' for x in suits[k])])


def solve(s):
    return run(cards(s))


def wrong_second_pass_from_input(s):
    # Feeds the original order, not the collected sequence, into the suit queues.
    return run(cards(s), second_from_input=True)


def wrong_sorted_queues(s):
    # Sorts the cards inside each rank queue, losing the arrival order.
    return run(cards(s), tidy=True)


def wrong_space_after_colon(s):
    # Prints "Queue1: A1" with a space after the colon.
    return run(cards(s), glue=' ')


def wrong_unique(s):
    # Treats the hand as a set, so repeated cards are dropped.
    return run(list(dict.fromkeys(cards(s))))


def fmt(c):
    return f'{len(c)}\n{" ".join(c)}\n'


def cases(r):
    deck = [x + y for x in 'ABCD' for y in '123456789']
    out = [fmt('D8 A6 C3 B8 C5 A1 B5 D3'.split())]
    out += [fmt(c.split()) for c in ['A1', 'D9', 'B5 B5', 'D3 C4 A4 C1', 'D1 C1 B1 A1', 'A9 A8 A7 A6 A5 A4 A3 A2 A1',
                                     'C7 C7 A7 C7 B7', 'D9 D9 D9 A1 A1 A1']]
    out.append(fmt(deck))
    out.append(fmt(deck[::-1]))
    for n in (5, 12, 36, 60):
        out.append(fmt([r.choice(deck) for _ in range(n)]))
    out.append(fmt(r.sample(deck, 36)))
    out.append(fmt(r.sample(deck, 20)))
    for _ in range(3):
        out.append(fmt([r.choice(deck) for _ in range(100)]))
    out.append(fmt([r.choice(['B2', 'B9', 'C2', 'C9']) for _ in range(100)]))
    out.append(fmt((deck[::-1] * 3)[:100]))
    return out
