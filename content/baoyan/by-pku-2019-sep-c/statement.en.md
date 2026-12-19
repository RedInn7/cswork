# Fewest Cells Through the Maze
A maze is a grid of R rows and C columns. Every cell is either open ground that can be walked on or an obstacle that cannot. Starting from the top-left cell, each move goes to an open cell directly above, below, left or right; diagonal moves and leaving the grid are not allowed. Find the smallest number of cells a walk to the bottom-right cell has to pass through, counting both the starting cell and the final cell. It is guaranteed that the bottom-right cell can be reached.

## Input
The first line holds two integers R and C (1 ≤ R, C ≤ 40), the number of rows and columns.
Each of the next R lines holds C characters describing one row: `.` is open ground and `#` is an obstacle, with no spaces in between. The top-left and bottom-right cells are always `.`.

## Output
One integer: the smallest number of cells passed through on the way from the top-left to the bottom-right cell, both ends included.

## Sample explanation
In sample 1 there is only one way: one step right along the first row, down to the second row, right to column 4, straight down to row 5, and one step right to the goal. That walk passes through 9 cells.

## Hints
- Every move costs the same, so use breadth-first search: expand outward from the start layer by layer, and the layer in which the goal first appears is the shortest distance.
- Store for each cell how many cells the walk to it passes through, with 1 for the start; the value at the goal is then the answer. If you count moves instead, remember to add the starting cell.
- Mark a cell as visited when it is pushed into the queue so that it is never queued twice.
- When R = C = 1 the start is the goal and the answer is 1.
