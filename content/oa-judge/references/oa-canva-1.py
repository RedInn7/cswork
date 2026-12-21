def solve(raw):
    s = raw.strip()
    up = s.count("U")
    down = s.count("D")
    left = s.count("L")
    right = s.count("R")
    return str(2 * (min(up, down) + min(left, right)))

if __name__ == "__main__":
    import sys
    print(solve(sys.stdin.read()))
