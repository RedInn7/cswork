# Mirror Teleport
A corridor of size 1 × n has cells numbered 0 to n − 1 from left to right. Each cell is open floor `.`, a wall `#`, the start `S` or the exit `T`. There is exactly one start and one exit, and walls cannot be entered.

Each step is one of the following:
- move to the adjacent cell on the left or right (staying inside the corridor and off the walls);
- cast the teleport spell: from cell x you land on the mirror cell n − x − 1. If the mirror cell is a wall the spell cannot be cast. The mirror cell may be the cell you stand on, and casting then still costs a step.

The spell may be cast any number of times. Find the fewest steps from the start to the exit.

## Input
The first line holds an integer n (2 ≤ n ≤ 1000).
The second line holds a string of length n made of `.`, `#`, `S` and `T`, in which `S` and `T` each appear once.

## Output
One integer: the fewest steps, or -1 if the exit cannot be reached.

## Sample explanation
The start is cell 0 and cell 1 next to it is a wall. One shortest route: teleport to 10, walk left to 9 and 8, teleport to 2, walk right to 3 and 4, teleport to 6, which is the exit. That is 1 + 2 + 1 + 2 + 1 = 7 steps.

## Hints
- Treat each cell as a vertex: join neighbouring cells that are not walls, and join each cell to its mirror cell when the mirror is not a wall. Every edge costs 1.
- With all edges of cost 1, breadth-first search gives shortest paths: the step count on first reaching a cell is its minimum.
- One teleport may not be enough, the sample needs three; do not just compare walking directly with teleporting once and then walking.
- Whether the spell works depends only on the landing cell being a wall or not, never on what lies in between.
- If the queue empties before the exit is reached, print -1.
