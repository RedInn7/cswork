# Throwing the Switches
A tram network has N intersections numbered 1 to N. From each intersection some one-way rails lead out, each to another intersection. Every intersection has a switch pointing at one of its outgoing rails; a tram entering the intersection can only leave along the rail the switch currently points at. To take another rail the driver must get out and set the switch to it by hand, which counts as one change.

Initially the switch of every intersection points at the first rail listed for it in the input. The driver wants to go from intersection A to intersection B. Find the minimum number of manual switch changes.

## Input
The first line holds three integers N, A and B (2 ≤ N ≤ 100, 1 ≤ A, B ≤ N), separated by single spaces.
Then N lines follow; line i describes intersection i. It starts with an integer Ki (0 ≤ Ki ≤ N-1), the number of rails leaving intersection i, followed by Ki distinct integers different from i: the intersections these rails lead to. The first of them is where the switch points initially. Rails are one-way: a rail from i to j does not let a tram go from j to i.

## Output
One integer: the minimum number of switch changes, or -1 if B cannot be reached from A at all.

## Sample explanation
The tram starts at intersection 2, whose switch initially points to 3, so it goes there; the switch at 3 initially points to 1, and the tram arrives. No switch was changed, so the answer is 0.

## Hints
- Make every rail a directed edge: the first one listed at an intersection has weight 0 (follow the switch), the others weight 1 (one change). The answer is the shortest path from A to B.
- With weights 0 and 1 a deque gives a 0-1 breadth-first search: push to the front after a weight 0 edge and to the back after a weight 1 edge.
- N is only 100, so Floyd or Dijkstra is easily fast enough as well.
- An ordinary level-by-level search is wrong here: the first time an intersection is reached need not be with the fewest changes.
- If A equals B the answer is 0; print -1 when B is unreachable.
