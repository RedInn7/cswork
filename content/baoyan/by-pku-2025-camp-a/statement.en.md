# Count the Peaks
Along a river there are n gauging stations from west to east, and you are given the water level measured at each. A station is a peak when its level is strictly higher than that of every station next to it: an inner station must beat both neighbours, the westernmost only the one to its east, and the easternmost only the one to its west. Count the peaks.

## Input
The first line holds an integer n (2 ≤ n ≤ 100).
The second line holds n integers, the levels from west to east, each between 0 and 10000.

## Output
One integer: the number of peaks.

## Sample explanation
In sample 1, 12 is above 8 and 7, and the easternmost 6 is above 3: 2 peaks.
In sample 2 the westernmost 8, the 3 in the middle and the second 2 are peaks; of the two adjacent 1s neither is above the other.
In sample 3 the two 3s are equal, so neither is a peak and the answer is 0.
Sample 4 has two stations, and the higher one is a peak.

## Hints
- Check each station: it is a peak exactly when every neighbour it has is strictly lower.
- The two ends have a single neighbour, so do not index out of range; or pad both ends with a value below every level and treat all stations alike.
- Equal is not higher: two adjacent stations with the same level are both not peaks.
