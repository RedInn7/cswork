# The Letter Safe
An old kind of safe has a combination lock that uses letters. A set of distinct uppercase letters is engraved on its door, and a number called target can be worked out separately. With each letter replaced by its position in the alphabet (A=1, B=2, ..., Z=26), the combination consists of 5 different letters v, w, x, y, z chosen from the set that satisfy, in this order,

v − w^2 + x^3 − y^4 + z^5 = target

where ^ means raising to a power. The combination is the 5 letters written one after another as vwxyz. If more than one choice satisfies the equation, the combination is the lexicographically greatest one, that is, the one that would come last in a dictionary.

For example, with target 1 and letters ABCDEFGHIJKL, FIECB satisfies the equation (6 − 9^2 + 5^3 − 3^4 + 2^5 = 1), but the lexicographically greatest solution is LKEBA.

## Input
Several lines, one query per line: a positive integer target (less than 12000000), a space, then 5 to 12 distinct uppercase letters.
The last line is `0 END`; it marks the end of the input and is not a query. There are at least 1 and at most 100 queries.

## Output
For each query print one line: the combination (5 uppercase letters), or `no solution` if no choice of letters satisfies the equation.

## Sample explanation
The first query is explained in the statement. For the third query, SOUGHT, the combination is GHOST: 7 − 8^2 + 15^3 − 19^4 + 20^5 = 3072997. In the fourth query no 5 letters satisfy the equation.

## Hints
- Picking 5 letters in order out of at most 12 gives only 12×11×10×9×8 = 95040 arrangements, so plain enumeration works.
- For the lexicographically greatest answer, sort the letters from largest to smallest and enumerate; the first arrangement that fits is the answer.
- The 5 letters must all be different: one letter cannot fill two positions.
