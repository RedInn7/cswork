# Cleaning Bomb
The streets of a city form a strict grid. A crossing has coordinates (x, y) where x and y are integers from 0 to 1024, giving 1025 × 1025 crossings. Garbage is piled at n of them and there is none anywhere else.

A single cleaning bomb of power d may be dropped on any crossing. Dropped on (x, y), its blast spreads as a square reaching d streets in each direction: the garbage at every crossing (x', y') with |x' − x| ≤ d and |y' − y| ≤ d is removed.

Find the largest amount of garbage one drop can remove, and how many different crossings achieve it.

## Input
The first line holds an integer d (1 ≤ d ≤ 50).
The second line holds an integer n (1 ≤ n ≤ 20).
Each of the next n lines holds three integers x, y, w (0 ≤ x, y ≤ 1024, 0 ≤ w ≤ 1000): crossing (x, y) holds w units of garbage. No crossing is listed twice.

## Output
One line with two integers separated by one space: the number of crossings where the drop removes the largest amount, and that largest amount.

## Sample explanation
With d = 1 a bomb covers 3 × 3 crossings. Only a drop on (5, 5) covers both (4, 4) and (6, 6), removing 10 + 20 = 30, so the answer is 1 crossing and an amount of 30.

## Hints
- Turn it around: which drops remove the pile at (x, y)? Exactly the crossings in the square of side 2d + 1 centred on it. Add w to each of them, then take the maximum and count it: at most 20 × 101 × 101 additions.
- A drop must be on a crossing of the city, so cut off the part of the square outside 0 to 1024, or you will count drops that do not exist.
- The best drop is often a crossing with no garbage; searching only the crossings that hold garbage misses it.
- The blast is a square, not the diamond of Manhattan distance at most d.
- If every w is 0 the maximum is 0 and all 1025 × 1025 crossings are best drops.
