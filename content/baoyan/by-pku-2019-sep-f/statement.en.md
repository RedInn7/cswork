# Repairing the Network One by One
There are N computers on a plane, numbered 1 to N; computer i is at (x_i, y_i). After an accident every computer is broken, and the crew is repairing them one at a time.

Two repaired computers can talk directly when the distance between them is at most d. A repaired computer can also relay for others: if A can communicate with C and C can communicate with B, then A and B can communicate, and a message may pass through any number of repaired computers. A computer that has not been repaired can neither communicate nor relay.

Process a list of operations in order. There are two kinds: repair one computer, or ask whether two computers can communicate right now. Answer every question.

## Input
The first line holds two integers N and d (2 ≤ N ≤ 1001, 0 ≤ d ≤ 20000).
Each of the next N lines holds two integers x_i and y_i (0 ≤ x_i, y_i ≤ 10000), the position of computer i. Different computers may share a position.
Every following line, up to the end of input, holds one operation in one of two forms:
`O p` (1 ≤ p ≤ N): repair computer p. Repairing a computer that is already repaired changes nothing.
`S p q` (1 ≤ p, q ≤ N, p ≠ q): ask whether computers p and q can communicate at this moment.
The whole input has at most 80000 lines and contains at least one question.

## Output
For each question print one line: `SUCCESS` if the two computers can communicate, otherwise `FAIL`.

## Sample explanation
The four computers stand on a vertical line, neighbours 1 apart, and d = 1. After computers 1, 2 and 4 are repaired, computer 4 is at distance 2 from computer 2 and computer 3 in between is still broken, so 1 and 4 cannot communicate: FAIL. Once computer 3 is repaired, 1, 2, 3, 4 form a chain of neighbours and 1 reaches 4 through 2 and 3: SUCCESS.

## Hints
- Treat "can communicate" as connectivity among repaired computers and maintain it with a disjoint-set union.
- Whenever a computer is repaired, scan all other repaired computers and merge with those at distance at most d. That happens at most N times, O(N) each.
- For a question, both computers must already be repaired and must lie in the same set.
- Compare squared distances: (x1 − x2)^2 + (y1 − y2)^2 ≤ d^2. Everything stays in integers, so there is no rounding error.
