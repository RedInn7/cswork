# Suspicious Bugs
A professor studies a rare species of bugs. He assumes that the bugs have exactly two genders and that two bugs interact only when their genders differ. Every bug carries a number on its back, and the professor has written down a list of interactions, each between two bugs. Decide whether the list agrees with his assumption: it does if every bug can be given a gender so that the two bugs of every recorded interaction have different genders; otherwise some interaction must have been between bugs of the same gender and the assumption is wrong.

## Input
The first line holds the number of scenarios (at least 1 and at most 10).
Each scenario starts with a line holding two integers separated by one space: the number of bugs n (1 ≤ n ≤ 2000) and the number of interactions m (m ≥ 0). Each of the next m lines holds two different integers separated by one space, the numbers of two bugs that interacted. Bugs are numbered consecutively from 1 to n, and the same pair may be recorded more than once.
The sum of m over all scenarios of one input is at most 100000.

## Output
For every scenario print two lines: first `Scenario #i:`, where i is the number of the scenario starting from 1; then `No suspicious bugs found!` if the list agrees with the assumption, or `Suspicious bugs found!` if it does not.

## Sample explanation
In the first scenario of sample 1 the pairs 1 and 2, 2 and 3, 1 and 3 all interacted. If 1 and 2 differ and 2 and 3 differ, then 1 and 3 must have the same gender, which clashes with the third record, so the answer is Suspicious bugs found!.
In the second scenario give bugs 1 and 3 one gender and bugs 2 and 4 the other, so the answer is No suspicious bugs found!.

## Hints
- With bugs as vertices and interactions as edges, the question is whether the graph is bipartite, that is, whether it has no cycle of odd length.
- Method one: run a BFS or DFS from every vertex that has no colour yet, giving neighbours opposite colours; an edge with two ends of the same colour means the list does not agree. The graph may be disconnected, so every component must be checked.
- Method two: a union-find that also stores whether each vertex has the same gender as its parent; keep that relation up to date when merging, and two bugs already in one set with the same gender are a clash.
- Labelling bugs in order of appearance is not enough: when two groups that were labelled separately become connected, one of them may have to be flipped as a whole.
- Clear the data of the previous scenario before starting the next one; the input is large, so read it with a fast method.
