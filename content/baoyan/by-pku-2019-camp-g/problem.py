LEVEL = '简单'
TAGS = ['二叉搜索树', '树的遍历']
SAMPLES = 1
MAX_N = (100, 26)


def datasets(s):
    out, cur = [], []
    for line in s.split():
        if line in '*$':
            out.append(cur)
            cur = []
            if line == '$':
                break
        else:
            cur.append(line)
    return out


def size(s):
    d = datasets(s)
    return len(d), max(sum(map(len, rows)) for rows in d)


def insert(tree, root, ch):
    # tree maps a letter to its [left, right] children.
    tree[ch] = [None, None]
    if root is None:
        return ch
    at = root
    while True:
        side = ch > at
        if tree[at][side] is None:
            tree[at][side] = ch
            return root
        at = tree[at][side]


def build(order):
    tree, root = {}, None
    for ch in order:
        root = insert(tree, root, ch)
    return tree, root


def preorder(tree, at):
    return '' if at is None else at + preorder(tree, tree[at][0]) + preorder(tree, tree[at][1])


def solve(s):
    return '\n'.join(preorder(*build(''.join(reversed(rows)))) for rows in datasets(s))


def wrong_forward(s):
    # Inserts the lines in the order given, making the first leaf the root.
    return '\n'.join(preorder(*build(''.join(rows))) for rows in datasets(s))


def wrong_levels(s):
    # Assumes each line is one level of the tree and prints the lines bottom-up without building it.
    return '\n'.join(''.join(reversed(rows)) for rows in datasets(s))


def wrong_inorder(s):
    # Builds the right tree but prints left subtree, root, right subtree.
    def inorder(tree, at):
        return '' if at is None else inorder(tree, tree[at][0]) + at + inorder(tree, tree[at][1])
    return '\n'.join(inorder(*build(''.join(reversed(rows)))) for rows in datasets(s))


def peel(order):
    # Removes the leaves of the tree built from this insertion order, round by round.
    tree, _ = build(order)
    rows = []
    while tree:
        leaves = sorted(ch for ch, kids in tree.items() if kids == [None, None])
        rows.append(''.join(leaves))
        for ch in leaves:
            del tree[ch]
        for kids in tree.values():
            for side in (0, 1):
                if kids[side] in leaves:
                    kids[side] = None
    return rows


def fmt(orders):
    return '\n*\n'.join('\n'.join(peel(o)) for o in orders) + '\n$\n'


LETTERS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'


def cases(r):
    def rand(k):
        return ''.join(r.sample(LETTERS, k))

    out = ['BDHPY\nCM\nGQ\nK\n*\nAC\nB\n$\n']
    out.append(fmt(['Z']))
    out.append(fmt([LETTERS]))
    out.append(fmt([LETTERS[::-1], 'AB', 'BA', 'MAZ', 'AZBYCXDW', 'NGTDKQWBFIMPSVY']))
    out.append(fmt([rand(r.randint(1, 8)) for _ in range(30)]))
    out.append(fmt([rand(r.randint(9, 26)) for _ in range(40)]))
    out.append(fmt([rand(26) for _ in range(100)]))
    return out
