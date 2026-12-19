# From One Prime to Another, Digit by Digit
A door plate shows a four-digit prime and must be changed into another four-digit prime. Each step changes exactly one digit, and after every step the number on the plate must still be a four-digit prime (the first digit cannot be 0). Changing one digit costs 1; find the least total cost.

For example, 1033 can be turned into 8179 like this: 1033 → 1733 → 3733 → 3739 → 3779 → 8779 → 8179, for a cost of 6.

## Input
The first line holds a positive integer T (1 ≤ T ≤ 100), the number of test cases.
Each of the next T lines holds two four-digit primes separated by a space (no leading zeros): the current number and the target.

## Output
For each test case print one line: the least cost, or `Impossible` if the target cannot be reached at all.

## Sample explanation
The first case is the example above, and 6 steps is the minimum.
In the second case going from 1373 to 8017 takes at least 7 steps.
In the third case the two numbers are equal, so nothing is changed and the cost is 0.

## Hints
- Treat every four-digit prime as a vertex and join two primes that differ in exactly one digit; the task is a shortest path between two vertices.
- All edges have weight 1, so breadth-first search is enough; a number has 4 positions with 10 digits each, at most 40 successors.
- Sieve the primes below 10000 first and look them up during the search.
- The thousands digit must not become 0, or the number would no longer have four digits.
- Remember to reset the visited marks between test cases.
