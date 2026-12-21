def solve(raw):
    values = list(map(int, raw.split()))
    if not values:
        return ""
    n, toys, start = values
    if not (1 <= n <= 100_000 and 1 <= toys <= 10**18 and 1 <= start <= n):
        raise ValueError("input outside the site-defined bounds")
    # D identifies the first child (1-based); each subsequent toy goes to
    # the next child in ascending circular order.
    return str((start - 1 + toys - 1) % n + 1)

if __name__ == "__main__":
    import sys
    print(solve(sys.stdin.read()))
