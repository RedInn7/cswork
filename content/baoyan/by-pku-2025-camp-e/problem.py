LEVEL = '中等'
TAGS = ['栈', '字符串']
SAMPLES = 5
MAX_N = 3000


def size(s):
    return len(s.strip('\n'))


def solve(s):
    stack = []
    for name in s.strip().split('/'):
        if name == '..':
            if stack:
                stack.pop()
        elif name and name != '.':
            stack.append(name)
    return '/' + '/'.join(stack)


def wrong_pops_empty_stack(s):
    # Goes up from the root without checking that there is a directory to leave.
    stack = []
    for name in s.strip().split('/'):
        if name == '..':
            stack.pop()
        elif name and name != '.':
            stack.append(name)
    return '/' + '/'.join(stack)


def wrong_any_dots(s):
    # Treats every name made only of dots as "go up", so "..." is not kept as a name.
    stack = []
    for name in s.strip().split('/'):
        if name == '.' or not name:
            continue
        if set(name) == {'.'}:
            if stack:
                stack.pop()
        else:
            stack.append(name)
    return '/' + '/'.join(stack)


def wrong_empty_root(s):
    # Glues "/" in front of each name, which prints nothing when no name is left.
    stack = []
    for name in s.strip().split('/'):
        if name == '..':
            if stack:
                stack.pop()
        elif name and name != '.':
            stack.append(name)
    return ''.join('/' + name for name in stack)


def wrong_keeps_double_slash(s):
    # Does not skip the empty names between consecutive slashes.
    stack = []
    for name in s.strip().split('/')[1:]:
        if name == '..':
            if stack:
                stack.pop()
        elif name != '.':
            stack.append(name)
    while stack and not stack[-1]:
        stack.pop()
    return '/' + '/'.join(stack)


LETTERS = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_'


def random_path(r, length, dots):
    out = ['/']
    total = 1
    while total < length:
        kind = r.random()
        if kind < dots:
            name = r.choice(['.', '..', '..', '...', '....', '.a', 'a.', '..b', 'c..d'])
        elif kind < dots + 0.15:
            name = ''
        else:
            name = ''.join(r.choice(LETTERS) for _ in range(r.randint(1, 6)))
        piece = name + '/'
        if total + len(piece) > length:
            piece = 'x' * (length - total)
        out.append(piece)
        total += len(piece)
    return ''.join(out)


def cases(r):
    out = ['/home/', '/home//foo/', '/home/user/Documents/../Pictures', '/../', '/.../a/../b/c/../d/./']
    out += ['/', '//', '/.', '/..', '/...', '/a', '/a/..', '/a/../..', '/a/./b/../../c/', '/..hidden/.git/..', '/a//b////c/d//././/..']
    out += ['/_1/2_/../../../x.y/..z/z../', '/a/b/c/../../../../../d', '/./././.', '/a/.../..../.....']
    for length, dots in [(20, 0.5), (40, 0.6), (80, 0.3), (200, 0.5), (1000, 0.4), (3000, 0.5), (3000, 0.2)]:
        out.append(random_path(r, length, dots))
    out.append('/' * 3000)
    out.append('/' + 'a/' * 1000 + '../' * 333)
    out.append('/' + '../' * 999 + 'ab')
    out.append('/' + 'q' * 2999)
    return [p + '\n' for p in out]
