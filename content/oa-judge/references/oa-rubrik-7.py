def solve(raw):
    words = iter(raw.split())
    answers = []
    for _ in range(int(next(words))):
        m = int(next(words))
        s = next(words)
        limits = [int(next(words)) for _ in range(26)]
        counts = [0] * 26
        left = best = 0
        for right, ch in enumerate(s):
            counts[ord(ch)-97] += 1
            while right-left+1 > min(limits[i] for i in range(26) if counts[i]):
                counts[ord(s[left])-97] -= 1
                left += 1
            best = max(best, right-left+1)
        answers.append(str(best))
    return "\n".join(answers)

if __name__ == "__main__":
    import sys
    print(solve(sys.stdin.read()))
