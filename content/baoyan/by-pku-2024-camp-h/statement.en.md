# Breaking the Matchstick Grid
Matchsticks of length 1 are laid out as an n × n grid of cells; the complete grid uses 2n(n+1) sticks. The grid contains squares of every size: (n−i+1)² squares of side i for each 1 ≤ i ≤ n. A 3 × 3 grid, for example, has 9 squares of side 1, 4 of side 2 and 1 of side 3.

Sticks are numbered from 1, row by row from top to bottom: first the top row of horizontal sticks, then the first row of vertical sticks, then the second row of horizontal sticks, the second row of vertical sticks, and so on, ending with the bottom row of horizontal sticks; inside a row the numbers run from left to right. A row of horizontal sticks has n sticks and a row of vertical sticks has n+1. For n = 3 the top horizontal row is 1, 2, 3, the first vertical row is 4, 5, 6, 7, the second horizontal row is 8, 9, 10, and so on, and the bottom horizontal row is 22, 23, 24.

A square is broken as soon as one stick on its boundary has been removed. The grid has already lost k sticks. Find the smallest number of further sticks that must be removed so that the squares of every size are all broken.

## Input
The first line holds an integer T (1 ≤ T ≤ 5), the number of data sets.
Each data set has two lines: an integer n (1 ≤ n ≤ 5); then an integer k (0 ≤ k ≤ 2n(n+1)) followed by k pairwise different integers, the numbers of the sticks already removed, each between 1 and 2n(n+1). Integers on a line are separated by spaces.

## Output
For each data set print one line with one integer: the smallest number of further sticks to remove. Print 0 if every square is broken already.

## Sample explanation
The first set of sample 1 is a complete 2 × 2 grid with 4 small squares and 1 large one. A stick belongs to at most 2 small squares, so breaking the 4 small squares takes at least 2 sticks, and those 2 must both be inner sticks, which do not touch the boundary of the large square; a 3rd stick is needed, and 3 sticks do suffice, so the answer is 3.
The second set is a 3 × 3 grid without sticks 12, 17 and 23. Four squares of side 1 and one square of side 2 are still whole; 3 more sticks break them all and fewer cannot.

## Hints
- First compute the boundary sticks of every square and store them as a set or a bitmask; for n = 5 there are 55 squares and 60 sticks.
- The task becomes: choose the fewest sticks so that every square still whole contains a chosen one. The answer is small, which suits iterative deepening: try 0, 1, 2 and so on.
- At each step take one square that is still whole and branch on which of its boundary sticks to remove; handling small squares first keeps the branching low.
- Prune with an estimate: greedily pick whole squares that share no stick with each other; each of them needs a stick of its own, so backtrack when their number exceeds the moves left.
- The greedy rule of always removing the stick that lies on the most whole squares does not guarantee the optimum.
