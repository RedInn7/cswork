# Time Machine Round Trip
A faulty time machine can only jump between moments numbered by positive integers in the following ways, and each jump is one operation:

- from moment X to X+1 or X−1;
- from moment X to X×2;
- when X is even, from moment X to X÷2.

Every moment visited on the way must be a positive integer. Starting at moment S, you have to reach moment T and then come back from T to S. Find the least number of operations for the whole round trip.

## Input
The first line holds a positive integer N (1 ≤ N ≤ 19), the number of data sets.
Each of the next N lines holds two positive integers S and T (1 ≤ S, T ≤ 999999, S ≠ T).

## Output
N lines, each with one positive integer: the least number of operations for that data set.

## Sample explanation
First set: 5→4→8→16→17 takes 4 operations and the same way back takes 4 more, 8 in total.
Second set: 4→8→4, 2 operations.

## Hints
- Every operation has an inverse (plus one and minus one, doubling and halving), so the way back costs exactly as much as the way there: the answer is twice the one-way shortest distance.
- One way is a shortest path in a graph, but the moments on it may go above the larger of S and T (for example 15→16→32→31), so do not bound the search too tightly.
- A level-by-level search from 1 to 999999 visits more than a million moments, which is slow for 19 data sets. Think about the shape of a shortest route: doubling and halving again later never pays off, so all halvings come before all doublings.
- One way is therefore the same as letting S and T each walk down with plus one, minus one and halving only, until they meet. On the way down only the two values around X/2^k matter at each level, and an odd moment may step either down or up before it is halved.
