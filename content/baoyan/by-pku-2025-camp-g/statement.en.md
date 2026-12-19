# Counting Gentle Pairs
There are n points in the plane; point i has integer coordinates (x_i, y_i), and different points may share the same coordinates. Take two points with different indices as an unordered pair. The pair is called gentle when the absolute value of the slope of the line through them is at most 1, that is |(y_i − y_j) / (x_i − x_j)| ≤ 1. Two special situations are settled as follows:

- two points with exactly the same coordinates (x_i = x_j and y_i = y_j) form a gentle pair;
- two points with the same x but different y (the slope does not exist) do not.

Count the gentle pairs.

## Input
The first line holds an integer n (1 ≤ n ≤ 2×10^5).
Each of the next n lines holds two integers x_i and y_i (0 ≤ x_i, y_i ≤ 10^9).

## Output
One integer: the number of gentle pairs.

## Sample explanation
Sample 1: the points are the corners of a square. The two horizontal sides have slope 0 and the two diagonals have slopes 1 and −1, so (0,0)-(1,1), (0,0)-(1,0), (1,1)-(0,1) and (1,0)-(0,1) are the 4 gentle pairs; (0,0)-(0,1) and (1,1)-(1,0) share their x and do not count.
Sample 2: the two copies of (0,0) coincide, which is one pair; each of them makes slope 1 with (1,1), two more pairs; with (1,2) the slope is 2, not gentle; (1,1) and (1,2) share their x. That is 3 pairs.

## Hints
- The condition is the same as |y_i − y_j| ≤ |x_i − x_j|: for coinciding points both sides are 0 and it holds; with equal x and different y the left side is positive and it fails. The two special situations need no separate handling.
- Checking every pair is O(n²), too slow for n = 2×10^5. Let u = x + y and v = x − y; then |dy| ≤ |dx| is the same as du·dv ≥ 0.
- It is easier to count the pairs that are not gentle: they have du·dv < 0, which after sorting by u means u strictly increases while v strictly decreases. This is inversion counting with strict inequalities.
- Sort by (u, v) ascending and count with a Fenwick tree or merge sort. Points with equal u, and points with equal v, must not be counted as inversions, so handle ties with care.
- The answer can be about 2×10^10, beyond the range of a 32-bit integer.
