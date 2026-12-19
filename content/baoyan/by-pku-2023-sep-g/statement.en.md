# The Longest Highway
An island country has N towns numbered 1 to N and no highways yet. A two-way highway can be built between any two towns, and its length is known. The government will build some highways so that every town can be reached from every other town by highway (drivers can change highways only at a town).

The total length does not matter; the government only wants the longest highway it builds to be as short as possible. Find that smallest possible length of the longest highway.

## Input
The first line holds an integer T (1 ≤ T ≤ 10), the number of test cases.
Each test case starts with a line holding an integer N (3 ≤ N ≤ 500). Then come N lines of N integers each; the j-th number on the i-th line is the length of a highway between towns i and j. The j-th number of line i equals the i-th number of line j; it is 0 when i = j, and between 1 and 65536 otherwise.
Every test case is followed by an empty line. The sum of N over the test cases of one input does not exceed 500.

## Output
For each test case print one line with one integer: the smallest possible length of the longest highway that still leaves all towns connected.

## Sample explanation
The three pairwise lengths are 990 (towns 1 and 2), 692 (towns 1 and 3) and 179 (towns 2 and 3). Two highways are needed to connect three towns; choosing 692 and 179 makes the longest one 692, and any choice that uses 990 is worse.

## Hints
- The longest edge of a minimum spanning tree is the smallest value the longest edge can take over all connected choices.
- The input is a full distance matrix with about N²/2 edges, so the O(N²) version of Prim without a heap is the most direct.
- Alternatively sort all edges and add them with a union-find (Kruskal): the edge that first joins everything together is the answer.
- The input is large (up to 250000 integers), so read it with a fast method.
