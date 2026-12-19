import heapq

LEVEL = '简单'
TAGS = ['堆', '数据结构']
SAMPLES = 1
MAX_N = (10, 100000)


def read(s):
    t = s.split()
    sets, k = [], 1
    for _ in range(int(t[0])):
        ops = []
        for _ in range(int(t[k])):
            k += 1
            if t[k] == '1':
                k += 1
                ops.append(int(t[k]))
            else:
                ops.append(0)
        k += 1
        sets.append(ops)
    return sets


def size(s):
    sets = read(s)
    return len(sets), sum(map(len, sets))


def solve(s):
    out = []
    for ops in read(s):
        heap = []
        for u in ops:
            if u:
                heapq.heappush(heap, u)
            else:
                out.append(heapq.heappop(heap))
    return '\n'.join(map(str, out))


def wrong_keeps_old_data(s):
    # Never clears the heap between data sets.
    out, heap = [], []
    for ops in read(s):
        for u in ops:
            if u:
                heapq.heappush(heap, u)
            else:
                out.append(heapq.heappop(heap))
    return '\n'.join(map(str, out))


def wrong_no_duplicates(s):
    # Keeps the numbers in a set, so equal numbers collapse into one.
    out = []
    for ops in read(s):
        heap, have = [], set()
        for u in ops:
            if u and u not in have:
                have.add(u)
                heapq.heappush(heap, u)
            elif not u:
                v = heapq.heappop(heap)
                have.discard(v)
                out.append(v)
    return '\n'.join(map(str, out))


def wrong_sift_down_one_child(s):
    # Hand-written heap whose sift-down only ever compares with the left child.
    out = []
    for ops in read(s):
        heap = []
        for u in ops:
            if u:
                heap.append(u)
                k = len(heap) - 1
                while k and heap[(k - 1) // 2] > heap[k]:
                    heap[k], heap[(k - 1) // 2] = heap[(k - 1) // 2], heap[k]
                    k = (k - 1) // 2
            else:
                out.append(heap[0])
                last = heap.pop()
                if heap:
                    heap[0] = last
                    k = 0
                    while 2 * k + 1 < len(heap) and heap[2 * k + 1] < heap[k]:
                        heap[k], heap[2 * k + 1] = heap[2 * k + 1], heap[k]
                        k = 2 * k + 1
    return '\n'.join(map(str, out))


def fmt(sets):
    return f'{len(sets)}\n' + ''.join(f'{len(ops)}\n' + ''.join(f'1 {u}\n' if u else '2\n' for u in ops) for ops in sets)


def mixed(r, n, top, push=0.6):
    # Random operations; a removal is only issued while something is stored.
    ops, held = [], 0
    for _ in range(n):
        if held and r.random() >= push:
            ops.append(0)
            held -= 1
        else:
            ops.append(r.randint(1, top))
            held += 1
    return ops


def cases(r):
    big = 1000000000
    out = [fmt([[1, 2, 3, 0, 0], [5, 1, 7, 0]])]
    out.append(fmt([[4, 0]]))
    out.append(fmt([[9, 9, 0, 0, 9, 0], [big, 1, 0, 0]]))
    out.append(fmt([[5, 6], [7, 0], [3, 8, 0, 0]]))
    out.append(fmt([[5, 3, 3, 3, 0, 0, 0, 0], [2, 2, 1, 0, 2, 0, 0, 0]]))
    out.append(fmt([mixed(r, 30, 5, 0.5) + [1, 0] for _ in range(10)]))
    out.append(fmt([mixed(r, 2000, 50) + [0], mixed(r, 2000, big, 0.5) + [1, 0], [7] * 500 + [0] * 500]))
    out.append(fmt([mixed(r, 9999, 100000, 0.55) + [0] for _ in range(10)]))
    out.append(fmt([mixed(r, 99999, big, 0.55) + [0]]))
    order = list(range(1, 50001))
    r.shuffle(order)
    out.append(fmt([[u * 19997 for u in order] + [0] * 50000]))
    return out
