# Triple or Halve
Infinitely many cells sit at the positive integers of a number line. You stand on cell n and want to reach cell m. A move is one of:

- `H`: jump from cell i to cell 3×i;
- `O`: jump from cell i to cell ⌊i/2⌋ (i divided by 2, rounded down). Cell 0 does not exist, so `O` cannot be used on cell 1.

Find the least number of moves and the matching sequence of moves, a string of `H` and `O`. If several sequences use the least number of moves, print the smallest one in dictionary order (`H` comes before `O`).

## Input
There are several data sets, at most 100.
Each is one line with two integers n and m (1 ≤ n, m ≤ 1000). It is guaranteed that m can be reached from n and that the least number of moves is at most 25.
The last line is `0 0`, which marks the end of the input and must not be processed.

## Output
For each data set print two lines: the least number of moves k, then the sequence of k moves. When n = m, k is 0 and the second line is empty.

## Sample explanation
Going from 1 to 6 takes at least 5 moves, and there are two ways:
`HHHOO`: 1 → 3 → 9 → 27 → 13 → 6;
`HHOHO`: 1 → 3 → 9 → 4 → 12 → 6.
They agree on the first two moves and `H` is smaller than `O` at the third, so the answer is `HHHOO`.

## Hints
- Use breadth-first search for the least number of moves: a state is the current cell, and each state has two outgoing moves.
- Cells on the way can be far above 1000 (the sample passes through 27), so do not limit the search to 1000; keep visited cells in a hash table.
- Always try `H` before `O` and keep only the first sequence that reaches each cell; the result is then the smallest shortest sequence in dictionary order.
- To keep the state count down, prune: with r moves left, a cell that is still above m after halving r times can never get there.
- If there are still too many states, also search a few levels backwards from m (the reverse of `O` leads to 2i and 2i+1, the reverse of `H` divides by 3 when divisible) and meet in the middle.
