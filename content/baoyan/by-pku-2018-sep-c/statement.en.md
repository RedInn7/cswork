# The Springboard Maze
A maze has N rows and M columns and is enclosed by an outer wall that cannot be crossed. Every cell is one of five kinds: `.` open floor, `#` an obstacle, `E` a springboard, `S` the rescuer's starting cell, `T` the cell of the person to be rescued. `S` and `T` each appear exactly once.

In one move the rescuer walks to the cell above, below, left or right, which takes 1 second; he cannot leave the maze or walk into an obstacle.

He starts with V batteries, each worth 1 point of energy. At any moment and in any cell he may throw away any number of batteries; they vanish and cannot be picked up again.

When he arrives on a springboard holding P points of energy (P ≥ 1), he may stay, or he may jump: he flies P cells ahead in the direction of the move that just brought him onto this cell, and lands there. Before jumping he may throw batteries away to make P smaller. Jumps obey these rules:

- the cells he flies over do not matter, and obstacles do not stop the flight;
- if he reaches the edge of the maze before covering P cells, the outer wall stops him and he lands on the cell next to the wall in that direction;
- if the landing cell is an obstacle he fails, so such a jump must not be chosen;
- if the landing cell is another springboard, he may jump again in the same direction (again after throwing batteries away if he likes) or stay;
- a jump uses up no batteries.

Jumping and throwing batteries take no time. Find the least number of seconds he needs to get from `S` onto the cell of `T`, either by walking onto it or by landing on it.

## Input
The input holds several test cases, at least 1 and at most 20.
The first line of a case holds three integers N, M and V (1 ≤ N, M ≤ 100, N × M ≥ 2, 0 ≤ V ≤ 10). The next N lines hold M characters each and describe the maze, with no spaces between the characters.
After the last case comes a line `0 0 0`, which ends the input and is not a case.
The cell counts N × M of all mazes in one input add up to at most 20000.

## Output
For every case print one line `Case #k: x`, where k is the number of the case starting from 1 and x is the least number of seconds, or -1 when the cell of T cannot be reached.

## Sample explanation
Coordinates below are (row, column), both counted from 0.
Case 1: from (3,3) he walks left for 1 second onto the springboard at (3,2) and jumps left with 3 points of energy; he should fly 3 cells but the wall stops him at (3,0). That cell is a springboard too, but his direction is left, so he stays. He walks down to (4,0) and back up to (3,0), 1 second each; now he arrives moving up, jumps 3 cells and lands on (0,0), the cell of T. The total is 3 seconds.
Case 2: he walks right for 1 second onto the springboard at (0,1), jumps with 3 points to (0,4) and again to (0,7), both springboards. At (0,7) he throws one battery away and with 2 points flies over the obstacle at (0,8) onto (0,9). The total is 1 second.
Case 3 has no springboard, so he walks round in 4 seconds. In case 4 obstacles shut S in and the answer is -1.

## Hints
- Use "cell plus remaining energy" as the state and run a breadth-first search by time: a step adds 1 second, jumps and thrown batteries add nothing.
- A jump happens only at the moment of arriving on a springboard, in the direction of arrival, so while handling one step you can expand the whole chain of landing cells; they all belong to the same second as the end of that step.
- Energy never grows. Arriving on a springboard with P points, he may jump with any energy from 1 to P, and after landing he holds exactly the energy he jumped with.
- At the same time in the same cell, more energy is never worse than less, because spare batteries can be thrown away at any time; this prunes a great many states.
- Handle a jump stopped by the wall separately: clamp the landing row and column to the maze.
- Clear the visited marks between test cases.
