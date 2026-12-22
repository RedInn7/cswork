def solve(raw):
    n, *cards = map(int, raw.split())
    k = cards.index(1)
    for i in range(n):
        if cards[(i + k) % n] != i + 1:
            return "-1"
    return str(k)

if __name__ == "__main__":
    import sys
    print(solve(sys.stdin.read()))
