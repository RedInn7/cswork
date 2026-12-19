# Climbing Without a 4
A staircase has n steps, and you climb from the ground to step n one move at a time. A move goes up between 1 and k steps, but the number of steps in a move must not contain the digit 4 in decimal: moves of 4, 14 or 41 steps are all forbidden. Two ways are different when they differ in the size of some move or in the number of moves. Count the ways to climb exactly n steps.

## Input
There are several data sets, at most 100.
Each is one line with two integers n and k (1 ≤ k ≤ n ≤ 50).
The last line is `0 0`, which marks the end of the input and must not be processed.

## Output
For each data set print one line with one integer: the number of ways. It may exceed the 32-bit range but always fits in a signed 64-bit integer.

## Sample explanation
In the first data set k = 1, so every move is a single step and there is 1 way.
In the second k = 2, every move is 1 or 2 steps, and the count for 10 steps is the Fibonacci number 89.
In the third k = 8, a move may be 1, 2, 3, 5, 6, 7 or 8 steps (not 4), which gives 71262 ways for 18 steps.

## Hints
- Let f[i] be the number of ways to land exactly on step i, with f[0] = 1. If the last move has size s, the way comes from f[i-s].
- f[i] is the sum of f[i-s] over every allowed s (1 ≤ s ≤ min(i, k) and s has no digit 4).
- Check every digit for a 4: besides numbers ending in 4, all of 40 to 49 are forbidden too.
- For n = 50 the answer is around 10^14, so use 64-bit integers in C++ or Java.
