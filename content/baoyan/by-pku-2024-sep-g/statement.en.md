# Truck Type Genealogy
A company has used N truck types. Each type has a code of exactly 7 lowercase letters, and all codes are different. The distance between two types is the number of positions where their codes differ; for example `aaaaaaa` and `abaaaac` are at distance 2.

At first there was a single type. Every other type was derived from exactly one other type, and derived types could be derived from again. A derivation plan names, for every type except the first one, the type it was derived from, so that every type traces back to the first. Each pair (original type, derived type) of the plan has a distance; let Q be the sum of these distances. The quality of the plan is 1/Q.

Which type came first is unknown and may be chosen freely. Find the plan of highest quality, that is, of smallest Q.

## Input
The input holds several data sets, at least 1 and at most 3.
Each data set starts with a line holding an integer N (2 ≤ N ≤ 2000), followed by N lines holding one code of 7 lowercase letters each. The codes of a data set are pairwise distinct.
A final line holding a single 0 ends the input and is not processed.

## Output
For each data set print one line `The highest possible quality is 1/Q.` with Q replaced by the smallest sum of distances. Note the full stop at the end.

## Sample explanation
Each of the last three codes differs from `aaaaaaa` in one letter, so all three are derived from it and Q = 1 + 1 + 1 = 3. Each of the three derivations costs at least 1, so 3 is the minimum.

## Hints
- Make every type a vertex and join every two vertices by an edge weighted with the distance of their codes. A plan is exactly a spanning tree of this graph and Q is its total weight, so the task asks for a minimum spanning tree.
- The graph is complete with N(N − 1)/2 edges, which suits Prim without a heap: keep the smallest distance from every vertex to the current tree, add the closest vertex each round and let it update the others, O(N²) in total.
- Prim updates the distance to the tree, min(old value, weight of this edge). Do not add the length of the way from the start as Dijkstra does.
- A type need not be derived from a type listed before it, nor from the first one: the order of the input does not matter.
- The output is a fixed sentence: letter case, spaces and the final full stop must match.
