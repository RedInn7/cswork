# Counting Squares
You are given n distinct lattice points in the plane. How many different squares have all 4 corners among them? The sides need not be parallel to the axes, and two squares are different when their sets of corners differ.

## Input
The input holds several data sets, at least 1 and at most 15.
Each data set starts with a line holding an integer n (1 ≤ n ≤ 1000), followed by n lines with two integers x and y each (−20000 ≤ x, y ≤ 20000), the coordinates of one point. The points of a data set are pairwise distinct.
A final line holding a single 0 ends the input and is not processed.

## Output
For each data set print one line with one integer: the number of squares formed by its points.

## Sample explanation
The 4 points of the first set are the corners of a unit square, so the answer is 1.
The second set is a 3 × 3 block of points: 4 squares of side 1, 1 square of side 2, and a tilted one with corners (1, 0), (2, 1), (1, 2), (0, 1), 6 in total.
The 4 points of the third set form a tilted square of side √29, so the answer is 1.

## Hints
- Trying every 4 points costs n to the fourth power. One side fixes a square: take two points p and q as a side, rotate the vector q − p by 90 degrees to get the other two corners, and look them up.
- Rotating (dx, dy) by 90 degrees counter-clockwise gives (−dy, dx). With all points in a hash set a lookup is O(1), so the whole count is O(n²).
- Mind the multiplicity: with ordered pairs (p, q) rotated to one side only, each square is found once per side, so divide by 4. Rotating to both sides or using unordered pairs changes the factor; check it on the samples.
- When packing a point into one integer as the hash key, remember negative coordinates: x × 20001 + y sends (0, 1) and (1, −20000) to the same key.
- Enumerating diagonals also works, but the midpoint and the half diagonal may not be integers, and integer division then reports squares that do not exist.
