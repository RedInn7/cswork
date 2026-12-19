# Trading Up
A market sells N goods numbered 1 to N, each owned by a different stallholder. You want to get good 1.

Every good has a list price P, and paying P coins buys it outright. Its owner also lists some trade-ins: if you first obtain good T and hand it over, you only pay V more coins for the owner's good. At most one trade-in can be used for a good, and the trade-in itself may be obtained the same way (bought outright, or traded for with yet another good).

Every stallholder has a rank L. The market has a rule: two people whose ranks differ by more than M have no dealings with each other, not even indirectly. So among all the stallholders you trade with during the whole process (the owner of good 1 included), any two must have ranks that differ by at most M. You are an outsider and have no rank.

Find the least number of coins needed to get good 1.

## Input
The first line holds two integers M and N (0 ≤ M ≤ 100, 1 ≤ N ≤ 100).
The goods are then described in the order 1 to N. Each starts with a line of three integers P, L and X (0 ≤ P ≤ 10000, 1 ≤ L ≤ 100, 0 ≤ X < N): the list price, the owner's rank and the number of trade-ins. X lines follow, each with two integers T and V (1 ≤ T ≤ N, T is not the good's own number, 0 ≤ V ≤ 10000): after handing over good T you pay only V more coins. The values of T listed for one good are all different.

## Output
One integer: the least number of coins.

## Sample explanation
Good 1 lists at 10000 and its owner has rank 3. Trading in good 3 leaves 5000 to pay; good 3 lists at 3000, and trading in good 4 leaves 200 to pay; good 4 costs 50 outright. The total is 5000 + 200 + 50 = 5250. The three owners involved have ranks 3, 2 and 2, which differ by at most 1, so the rule holds.
The route through good 2 costs 8000 + 200 + 50 = 8250 and buying outright costs 10000, both more.

## Hints
- Treat a trade-in of T for good i with V more coins as an edge from T to i of weight V, and add a source with an edge to every good weighted by its list price. The task is the shortest path from the source to good 1.
- The rank rule covers everyone you deal with as a whole. Checking only neighbouring owners, or only against the owner of good 1, is wrong: with ranks 1, 3, 5 and M = 2 each neighbouring pair is fine, yet 1 and 5 cannot both appear.
- All ranks used must fit in a window of width M that contains L1, the rank of the owner of good 1. Try every lower end lo from L1 - M to L1, keep only goods with rank in [lo, lo + M], and run one shortest-path search.
- Take the minimum over all windows. With N at most 100 a plain Dijkstra per window is fast enough.
