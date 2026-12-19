# K-th Shortest Route
A town has N stations numbered 1 to N and M one-way roads between them, each with a travel time. Two stations may be joined by several roads, and a road may start and end at the same station.

A route from S to T is a sequence of roads, at least one, that starts at S, follows the roads one after another in their direction and ends at T. A route may pass the same station or the same road repeatedly, including S and T themselves. Its length is the sum of the travel times of the roads it follows, counting a road each time it is used. Two routes are different whenever their sequences of roads differ, even if their lengths are equal.

Sort all routes from S to T by length, giving routes of equal length separate ranks. Find the length of the route at rank K.

## Input
The first line holds two integers N and M (1 ≤ N ≤ 1000, 0 ≤ M ≤ 100000).
Each of the next M lines holds three integers A, B, W (1 ≤ A, B ≤ N, 1 ≤ W ≤ 100): a one-way road from A to B with travel time W.
The last line holds three integers S, T, K (1 ≤ S, T ≤ N, 1 ≤ K ≤ 1000).

## Output
One integer: the length of the K-th shortest route, or -1 if there are fewer than K routes from S to T.

## Sample explanation
The shortest route from 1 to 2 is the road of length 5. The second shortest is 1 → 2 → 1 → 2 with length 5 + 4 + 5 = 14.

## Hints
- A route needs at least one road, so when S = T staying put is not a route and the shortest route is a round trip from S back to S. A common way to code this is to count staying put as well and add 1 to K when S = T.
- First run Dijkstra from T on the reversed graph to get h, the shortest distance from every station to T. Stations that cannot reach T can be dropped.
- A* search: keep (length so far + h[station], station) in a priority queue and always expand the smallest. The k-th time T leaves the queue, that is the length of the k-th shortest route; a station that has left the queue more than K times need not be expanded again.
- Different routes of the same length count separately, so do not remove duplicate lengths; several roads between the same two stations must all be kept, not just the shortest.
- In the worst case the A* queue grows very large. A sturdier method gives every road outside the shortest-path tree a detour cost w + h[end] − h[start]; a route is then a sequence of detour roads, and a persistent mergeable heap lists them in increasing cost with only K extractions.
