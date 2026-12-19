# Cutting the Cycles of a DFS Tree
You are given a connected undirected graph G together with a spanning tree T obtained by a depth-first search of G from vertex 1. Edges of G outside T are called non-tree edges.

A cycle made of exactly one non-tree edge and some tree edges is a T-simple cycle: every non-tree edge, together with the tree path between its two endpoints, forms one such cycle.

Choose some edges of G (tree edges and non-tree edges are both allowed) so that every T-simple cycle contains at least one chosen edge. Find the minimum number of edges to choose.

## Input
The input holds several test cases, at most 4.
Each test case starts with a line of two integers n and m (2 ≤ n ≤ 2000, n-1 ≤ m ≤ 20000), the numbers of vertices and edges; vertices are numbered 1 to n.
Each of the next m lines holds two integers x and y (1 ≤ x, y ≤ n, x ≠ y), an undirected edge between x and y. The first n-1 of these edges are exactly the edges of T, which was produced by a depth-first search from vertex 1; the parent is not necessarily written first. No two vertices are joined by more than one edge.
The last line is `0 0` and ends the input.

## Output
For each test case print one line with one integer: the minimum number of edges to choose.

## Sample explanation
Case 1: the tree edges are 1-2, 4-2 and 3-2. The non-tree edge 1-3 closes the cycle 1-2-3 and the non-tree edge 4-1 closes the cycle 1-2-4. Both pass through the tree edge 1-2, so choosing it alone is enough.
Case 2: there are 5 non-tree edges. The tree edges 1-2, 1-3 and 3-5 together touch every cycle. The cycles 1-2-9, 3-5-7 and 1-3-6 share no edge with each other, so fewer than 3 edges cannot do.

## Hints
- In a depth-first search tree every non-tree edge joins an ancestor and a descendant. So each cycle is a vertical tree path from an ancestor straight down to a descendant, plus the non-tree edge.
- A non-tree edge lies on its own cycle only, so any tree edge of that cycle is at least as good a choice. The task becomes: choose the fewest tree edges so that every given vertical path contains a chosen edge.
- Greedy: handle the paths from the deepest upper endpoint to the shallowest. When a path has no chosen edge yet, choose its topmost tree edge (the first one below its upper endpoint).
- Do not walk the path every time to see whether it holds a chosen edge. For each chosen tree edge add 1 to the whole subtree of its lower endpoint; the path holds a chosen edge exactly when the value at its lower endpoint exceeds the value at its upper endpoint. Subtree add and point query are an Euler tour plus a Fenwick tree.
- To find the first edge below the upper endpoint, climb from the lower endpoint, or binary search the Euler intervals of the upper endpoint's children.
