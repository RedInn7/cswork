# Jolly Sequence
You are given a sequence of n integers. Subtract each pair of adjacent elements and take the absolute value, which gives n − 1 differences. The sequence is called jolly when these differences, sorted in increasing order, are exactly 1, 2, ..., n − 1, each value appearing once. For example, 1 4 2 3 has differences 3, 2, 1, which sort to 1, 2, 3, so it is jolly. A sequence with a single element has no differences and counts as jolly too. Decide whether the given sequence is jolly.

## Input
A single line: first an integer n (0 < n < 3000), the length of the sequence, followed by the n integers of the sequence in order. The absolute value of every element is at most 1,000,000,000. Adjacent numbers are separated by one space.

## Output
One line: `Jolly` if the sequence is jolly, otherwise `Not jolly`.

## Sample explanation
In sample 1 the sequence is 1 4 2 3. The absolute differences of adjacent elements are 3, 2, 1, which cover 1 to 3 exactly, so the answer is Jolly.

## Hints
- Keep a marker array of length n. For each difference d, first check that it lies between 1 and n − 1, then check that it has not been seen before.
- If all n − 1 differences lie between 1 and n − 1 and are pairwise distinct, each value appears exactly once, so no real sorting is needed.
- Take the absolute value of each difference; two elements can differ by up to 2,000,000,000, which overflows a signed 32-bit subtraction.
- When n = 1 there are no differences: print Jolly straight away.
