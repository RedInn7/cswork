# Walk Back to Landmark 1
A field has N landmarks numbered 1 to N and T two-way trails; each trail joins two landmarks and has a length. You stand at landmark N and want to walk along trails to landmark 1. A route is guaranteed to exist; find the shortest distance.

Two landmarks may be joined by more than one trail, and both ends of a trail may be the same landmark.

## Input
The first line holds two integers T and N (1 ≤ T ≤ 2000, 2 ≤ N ≤ 1000); note that the number of trails comes first.
Each of the next T lines holds three integers: the two landmarks the trail joins, then its length (between 1 and 100).

## Output
One integer: the shortest distance from landmark N to landmark 1.

## Sample explanation
Starting at 5 and passing 4, 3 and 2 to reach 1 takes 20 + 20 + 30 + 20 = 90, shorter than the direct trail of length 100.

## Hints
- This is a single-source shortest path with positive weights: run Dijkstra from landmark N (or from 1, since trails are two-way).
- Trails are two-way, so add both directions when building the graph.
- The first line gives T before N; do not read them the other way round.
- With an adjacency matrix, keep the shortest of several trails between the same pair instead of letting a later one overwrite an earlier one.
- N is only 1000, so the O(N²) version without a heap is fast enough.
