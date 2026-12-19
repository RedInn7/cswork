# Inversions Beyond Double
You are given a sequence of N integers a1, a2, ..., aN. Two positions i < j form an important inversion when ai > 2·aj, that is, the earlier number is strictly greater than twice the later one. Count the important inversions of the sequence.

## Input
The first line holds an integer N (1 ≤ N ≤ 100000).
The second line holds N integers a1, a2, ..., aN (0 ≤ ai ≤ 10000000), separated by single spaces.

## Output
One integer: the number of important inversions. It may not fit in a 32-bit integer.

## Sample explanation
The sequence is 0 9 8 7 6 5 4 3 2 1. Starting from 9 there are 4 pairs: (9,4), (9,3), (9,2), (9,1). From 8 there are 3 (with 3, 2, 1), from 7 also 3, from 6 there are 2, from 5 there are 2, from 4 there is 1 and from 3 there is 1 (3 > 2×1): 16 in total. The leading 0 is not greater than twice anything.

## Hints
- Checking every pair takes N² comparisons, too slow for N around a hundred thousand; aim for N log N.
- Merge sort: before merging two sorted halves, use a pointer that only moves forward to count, for each number of the right half, how many numbers of the left half exceed twice it; then merge as usual.
- A Fenwick tree works too: scan left to right, for each aj ask how many earlier numbers exceed 2·aj, then insert aj. Values are large, so compress them first.
- The comparison is strict: 0 is not greater than twice 0, and equality does not count.
- The count can reach about five billion, so use a 64-bit counter.
