# Heaviest Increasing Subsequence
You are given a sequence of N integers. Pick some of its elements (at least one) and keep them in their original order; if every picked number is strictly greater than the one before it, the result is an increasing subsequence. For example, the sequence (1, 7, 3, 5, 9, 4, 8) has increasing subsequences such as (1, 7), (3, 4, 8) and (1, 3, 5, 9). Among all increasing subsequences, find the largest possible sum of elements.

The subsequence with the largest sum need not be the longest: in (100, 1, 2, 3) the longest increasing subsequence is (1, 2, 3), yet the largest sum comes from the single element (100).

## Input
The first line holds an integer N (1 ≤ N ≤ 1000), the length of the sequence.
The second line holds the N integers of the sequence in order, each between 0 and 10000; values may repeat.

## Output
One integer: the largest sum of an increasing subsequence.

## Sample explanation
In sample 1, picking (1, 3, 5, 9) gives 18. No other choice beats it; for instance (1, 3, 5, 8) sums to 17 and so does (1, 7, 9).

## Hints
- Let f[i] be the largest sum of an increasing subsequence that ends at element i.
- f[i] is a[i] plus the largest f[j] over all j < i with a[j] < a[i]; when there is no such j, f[i] = a[i].
- The answer is the largest f[i] overall, not necessarily f[N].
- Increasing means strictly increasing: two equal numbers cannot both be taken next to each other.
