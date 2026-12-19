# Laying Cables
A campus has P machine rooms numbered 1 to P. A survey lists R routes along which a cable may be laid; each route joins two different rooms and comes with the cable length it needs, and there may be several routes between the same pair of rooms. It is guaranteed that if every route were used, any two rooms would be connected directly or indirectly.

Choose some of the routes so that any two rooms are still connected directly or indirectly and the total cable length is as small as possible. Print that smallest total length.

The input holds several data sets; answer each one.

## Input
The input consists of several data sets, at most 10.
The first line of a data set holds two integers P and R (1 ≤ P ≤ 50, 0 ≤ R ≤ 5000). Each of the next R lines holds three integers u, v and w: a route of length w between rooms u and v (1 ≤ u, v ≤ P, u ≠ v, 1 ≤ w ≤ 100). The two ends of a route may be written in either order.
Consecutive data sets are separated by an empty line. After the last data set comes a line holding a single 0, which marks the end of the input and is not processed.

## Output
For each data set print one line with one integer: the smallest total length.

## Sample explanation
Sample 1 has 4 data sets. The first has a single room, so no cable is needed and the answer is 0. In the second there are three routes between the two rooms, and the shortest, 17, is chosen. In the third, the route of length 5 joins rooms 1 and 3 and the route of length 11 joins rooms 2 and 3, 16 in total. In the fourth, choose 1-2 (5), 1-5 (6), 2-3 (7) and 2-4 (8), 26 in total.

## Hints
- This is the minimum spanning tree problem; Kruskal or Prim both work.
- Kruskal: sort the routes by length and use a union-find structure to check whether the two ends are already connected; take the route if they are not.
- When several routes join the same pair of rooms only the shortest can matter; with an adjacency matrix keep the minimum, and do not let a later route overwrite an earlier one.
- Taking the P − 1 shortest routes is wrong, because they may form a cycle.
- Stop when P = 0 is read; note that no R follows on that line.
- With P = 1 there are no routes and the answer is 0.
