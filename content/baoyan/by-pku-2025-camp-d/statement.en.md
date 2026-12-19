# Mountain Route
A mountain has N scenic spots, and you are given their altitudes in order of their numbers. A team picks some spots to visit under three rules: spots are visited in increasing order of number (spots may be skipped); two spots visited one after the other never have the same altitude; and once the team has gone downhill (to a spot lower than the previous one), it may only keep going lower. Find the largest number of spots it can visit.

## Input
The first line holds an integer N (2 ≤ N ≤ 1000).
The second line holds N integers, the altitudes in order, each between 0 and 1000.

## Output
One integer: the largest number of spots.

## Sample explanation
The team can visit the spots at 150, 200, 160 and 130: up to 200, then down all the way. No valid route has 5 spots, so the answer is 4.

## Hints
- A valid route is a strictly increasing subsequence followed by a strictly decreasing one; either part may be just the summit.
- Try every summit i: with up[i] the longest strictly increasing subsequence ending at i and down[i] the longest strictly decreasing one starting at i, the answer is the largest up[i] + down[i] − 1.
- N is only 1000, so an O(N²) dynamic programme for each array is enough; fill down from right to left.
