# Nuclear Plant
A nuclear plant has N pits in a straight line. Each pit either holds nuclear material or stays empty. If M consecutive pits all hold material, the plant explodes.

Count the ways to fill the pits without an explosion. Leaving every pit empty counts as one way.

## Input
One line with two positive integers N and M (1 < N < 50, 2 ≤ M ≤ 5).

## Output
One integer: the number of ways that do not explode.

## Sample explanation
For N = 4 and M = 3 there are 2^4 = 16 ways to fill 4 pits. Three of them explode: the first three pits filled and the fourth empty, the last three filled and the first empty, and all four filled. So the answer is 16 − 3 = 13.

## Hints
- Let the state be the length of the filled run at the end: f[i][j] counts the ways for the first i pits that end with exactly j filled pits (0 ≤ j < M).
- Leaving pit i empty resets j to zero and collects every state of the previous position; filling it moves j − 1 to j.
- One dimension is enough as well: f[i] = 2·f[i−1] − f[i−M−1]; at i = M the subtracted term is 1, and for i < M nothing is subtracted.
- For N close to 50 the answer does not fit in 32 bits, so use a 64-bit integer.
