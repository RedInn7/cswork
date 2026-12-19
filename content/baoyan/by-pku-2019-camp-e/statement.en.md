# A Move on the Triangular Board
The board is a regular triangle of points arranged in N rows from top to bottom; row i has i points, and (i, j) is the j-th point from the left in row i. Each point of a row sits above the middle of two neighbouring points of the next row, so (i, j) has up to six adjacent points: (i, j-1) and (i, j+1) in its own row, (i-1, j-1) and (i-1, j) in the row above, and (i+1, j) and (i+1, j+1) in the row below (those outside the board do not count).

Several players each have a number from 1 to 9, and every stone carries its owner's number. A point holds at most one stone; a point without a stone is empty. Stones with the same number that are adjacent belong to the same group, and this carries over chains of adjacent stones, so a group is a connected set of equal-numbered stones.

When it is the turn of player C, the player must put one of their own stones on an empty point. Then every group on the board is examined, including the group of the stone just placed: if no stone of a group is adjacent to an empty point, the whole group is removed. All groups are judged on the position right after the placement and removed at the same time. The score of the move is the number of removed stones of other players minus the number of removed stones of player C.

Given the current position, find the highest score player C can get with this move.

## Input
There are several data sets, at most 50.
Each starts with a line holding two integers N and C (3 ≤ N ≤ 10, 1 ≤ C ≤ 9). N lines follow; line i holds i integers, the states of (i, 1) to (i, i): 0 for an empty point and 1 to 9 for the number on the stone there. A line may start with some spaces, and the numbers on a line are separated by spaces. The board has at least one empty point.
The last line is `0 0`, which marks the end of the input and must not be processed.

## Output
For each data set print one line with one integer: the highest score of the move, which may be negative.

## Sample explanation
First data set: player 4 plays at (3, 2). Now the two stones numbered 2 at (1, 1) and (2, 1), the stone numbered 3 at (2, 2) and the three stones numbered 1 in the lower left are no longer next to an empty point, so 6 stones of other players are removed. The three stones numbered 4 form one group next to the empty point (4, 4) and stay. The score is 6.
Fourth data set: one empty point is left and player 1 has to play there. The ten stones numbered 1 then form one group with no empty point beside it and are all removed, for a score of -10.
Eleventh data set: the board is empty, so no stone can be removed wherever the stone goes, and the score is 0.

## Hints
- The board has at most 55 points, so try every empty point as the move and simulate.
- To simulate, place the stone, then flood fill (depth-first or breadth-first) to find each group while noting whether any of its stones touches an empty point.
- A group that touches no empty point adds to or subtracts from the score depending on whether its number equals C. The group of the stone just placed may be removed too.
- The best score can be negative, so start the maximum from a very small value, not from 0.
- There are only six directions of adjacency; (i-1, j+1) and (i+1, j-1) are not adjacent.
