# Maze Answer Checker
Consider this maze-building task: on a grid of points W wide and H high, a point has coordinates (x, y) with 0 ≤ x < W and 0 ≤ y < H, and the lower-left corner is (0, 0). One may move between two adjacent points (differing by 1 horizontally or vertically). A route starting at (0, 0) is given as a string of the characters `R` (x plus 1), `L` (x minus 1), `U` (y plus 1) and `D` (y minus 1); it stays inside the grid and never visits a point twice. The task is to put walls between some pairs of adjacent points (two points with a wall between them cannot be passed between directly) so that:

1. the given route is the only shortest route from the start to the end of the route;
2. no wall is redundant: after removing any single wall, condition 1 no longer holds.

That task has many valid answers, so it needs a checker. You are given the input of the task together with the walls submitted by a contestant; decide whether the submission is correct, which means both conditions hold.

## Input
The first line holds an integer t (1 ≤ t ≤ 10), the number of test cases. Each test case consists of:
a line with two integers W and H (1 ≤ W, H ≤ 100);
a line with a string, the route, made only of `R`, `L`, `U`, `D` with no spaces and of length at least 1;
a line with an integer M (0 ≤ M ≤ 2·W·H), the number of walls submitted;
M lines, each with four integers x1 y1 x2 y2: a wall between (x1, y1) and (x2, y2). Both points are guaranteed to lie in the grid and to be adjacent, and no wall is listed twice; the two points may come in either order.

## Output
For each test case print one line: `CORRECT` if the submission is correct, `INCORRECT` otherwise.

## Sample explanation
Sample 1 has two test cases.
The first is an 8×5 grid with a route of 19 steps ending at (7, 4). The 19 submitted walls block every other way that is shorter or equally long, and removing any one of them opens another way of at most 19 steps, so the verdict is CORRECT.
The second is a 4×3 grid; the route RRRUU ends at (3, 2) after 5 steps. Only two walls are submitted, and going up twice and then right three times also takes 5 steps without meeting a wall, so the given route is not the only shortest one and the verdict is INCORRECT.

## Hints
- Walk along the route first: if the route itself crosses a wall, the verdict is INCORRECT at once.
- With the walls in place, run one breadth-first search from the start to get ds and one from the end to get de. With L the route length, ds at the end point must be exactly L.
- Uniqueness: a point c off the route with ds[c] + de[c] ≤ L gives another way no longer than the given route. A different shortest route through route points only cannot exist (think about ds at each of them).
- Necessity: for a wall between a and b, removing it creates a new way exactly when ds[a] + 1 + de[b] ≤ L or ds[b] + 1 + de[a] ≤ L. If neither holds, the wall is redundant.
- Unreachable points must count as infinitely far. If −1 marks "not reached", adding it up directly makes a redundant wall look necessary.
- Two searches per test case are enough; do not search again for every wall removed.
