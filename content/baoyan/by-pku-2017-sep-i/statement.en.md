# Splitting into Accounting Periods
You know the spending of each of the next N days. Cut these N days, in order, into exactly M accounting periods: each period is one day or several consecutive days, and every day belongs to exactly one period. The spending of a period is the sum over its days.

Choose the cuts so that the largest period spending is as small as possible, and print that minimum.

## Input
The first line holds two integers N and M (1 ≤ M ≤ N ≤ 100000) separated by one space.
Each of the next N lines holds one integer, the spending of each day in order, each between 1 and 10000.

## Output
One integer: the smallest possible value of the largest period spending.

## Sample explanation
Make the first two days one period (100 + 400 = 500), days three and four another (300 + 100 = 400), and each of the last three days its own period (500, 101, 400); the largest is 500. Day five alone already needs 500, so nothing smaller is possible.

## Hints
- Finding the best cuts directly is awkward; ask instead: given a cap X, can the days be cut into at most M periods whose sums are all at most X?
- That check is greedy: keep adding days, start a new period only when one more day would exceed X, and count the periods.
- A larger X is easier to satisfy, so binary search on X. With fewer than M periods you can split one further without raising the maximum, so "at most M" is enough.
- The lower bound of the search is the largest single day and the upper bound is the total; starting below the largest day breaks the greedy check.
- The total is at most 10^9, which fits in a signed 32-bit integer.
