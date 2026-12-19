# The Three-Way Food Chain
The animals of an island fall into three kinds A, B and C that prey on each other in a circle: A eats B, B eats C and C eats A. There are N animals numbered 1 to N; each belongs to one of the three kinds, but nobody knows which.

An observer makes K statements one after another, each of one of two forms:

- `1 X Y`: X and Y are of the same kind.
- `2 X Y`: X eats Y.

Some statements are true and some are false. Judge them in order; a statement is false if any of the following holds, and true otherwise:

1. it contradicts the earlier statements that were judged true;
2. X or Y is greater than N;
3. it says that X eats X.

Count the false statements among the K.

## Input
The first line holds two integers N and K (1 ≤ N ≤ 50000, 0 ≤ K ≤ 70000), separated by one space.
Each of the next K lines holds three integers D, X and Y separated by single spaces. D is 1 or 2, the form of the statement, and 1 ≤ X, Y ≤ 99999.

## Output
One integer: the number of false statements.

## Sample explanation
Statement 1 mentions 101, which exceeds N = 100: false.
Statements 2 and 3, "1 eats 2" and "2 eats 3", contradict nothing and are true; they imply that 3 eats 1.
Statement 4 says 3 eats 3: false.
Statement 5 says 1 and 3 are of the same kind, which contradicts "3 eats 1": false.
Statement 6, "3 eats 1", and statement 7, "5 and 5 are of the same kind", are true.
That makes 3 false statements.

## Hints
- A false statement imposes nothing: drop it once judged. Only true statements are recorded.
- Weighted union-find: each node stores its relation to its parent (0 same kind, 1 eats the parent, 2 is eaten by the parent), and relations add modulo 3 under path compression and union. When two animals are already in one set, their relations to the root give their mutual relation; a statement that disagrees is false.
- Another way splits each animal into three nodes (itself, its prey, its predator): a true statement is three unions, and a false one shows up as two nodes being connected that should not be.
- Check the numbers against N before touching any array, and check both X and Y.
- "X and X are of the same kind" is always true; "X eats X" is always false.
