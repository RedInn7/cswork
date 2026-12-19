# Collapsing Tiles
A field of square tiles stretches without end in every direction. You stand on one tile, and each step takes you to an adjacent tile to the north, east or west; you may never go south. Every tile you have stood on, the starting one included, collapses at once and cannot be stepped on again.

In how many different ways can you take exactly n steps? Two walks are different if they differ in the direction of at least one step.

## Input
One integer n (1 ≤ n ≤ 20), the number of steps.

## Output
One integer: the number of different walks.

## Sample explanation
With 2 steps, the first step can go north, east or west. After a north step all three directions are open; after an east step you cannot go back west, so only north and east remain; after a west step only north and west remain. That is 3 + 2 + 2 = 7 walks.

## Hints
- Since you cannot go south, each row is entered from below only once; inside a row, once you have moved east you can no longer move west (that tile has collapsed), and vice versa.
- Classify walks by their last step: after a north step three directions are possible, after an east or west step only two.
- With f(n) as the answer this gives f(n) = 2·f(n−1) + f(n−2), where f(0) = 1 and f(1) = 3.
