# Cutting Out Equal Blocks
You have a sequence of positive integers. In one operation you pick a block of adjacent elements that all have the same value (at least one element) and cut the whole block out; what remains on its left and on its right then closes up and becomes adjacent. So equal values that were apart can join into one block once everything between them has been cut out, and then go in a single cut. What is the smallest number of cuts that removes the entire sequence?

## Input
The first line holds an integer T (1 ≤ T ≤ 5), the number of data sets.
Each data set has two lines: the first holds an integer N (1 ≤ N ≤ 200), the length of the sequence; the second holds the N positive integers of the sequence, each at most 10^9.

## Output
For each data set print one line of the form `Case n: x`, where n is the number of the data set, starting from 1, and x is the smallest number of cuts. There is one space after the colon.

## Sample explanation
The first data set of sample 1 is 2 8 9 7 7 6 9 4. Cut out 7 7 to leave 2 8 9 6 9 4; cut out 6, which brings the two 9s together, and cut 9 9 at once; the remaining 2, 8 and 4 take one cut each, 6 cuts in total.
The second data set needs 11 cuts in the same manner.

## Hints
- First merge adjacent equal values into one; the answer does not change, and afterwards neighbours always differ.
- Use interval dynamic programming: let f[i][j] be the fewest cuts that remove elements i through j.
- Think about how element j leaves: either in a cut of its own, f[i][j] = f[i][j-1] + 1; or in the same cut as an equal element k inside the range, which requires clearing k+1 through j-1 first, f[i][j] = f[i][k] + f[k+1][j-1].
- Joining only when the two ends of a range are equal is not enough: the partner of element j may lie in the middle of the range.
- Do not forget the `Case n: ` prefix; data sets are numbered from 1.
