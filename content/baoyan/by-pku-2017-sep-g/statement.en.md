# Counting Solutions of a Cubic Equation
Consider the equation

`a1·x1^3 + a2·x2^3 + a3·x3^3 + a4·x4^3 + a5·x5^3 = 0`

where the coefficients a1 to a5 are given integers and each unknown x1 to x5 may only be a non-zero integer between −50 and 50. Count the solutions (x1, x2, x3, x4, x5); two solutions are different as soon as one unknown differs.

## Input
One line with five integers a1, a2, a3, a4, a5 separated by spaces, each between −50 and 50.

## Output
One integer: the number of solutions.

## Sample explanation
With coefficients 37, 29, 41, 43, 47, exactly 654 of all combinations of the 100 possible values per unknown satisfy the equation.

## Hints
- Enumerating all five unknowns gives 100^5 = 10^10 combinations, which is too slow.
- Rewrite the equation as `a1·x1^3 + a2·x2^3 = −(a3·x3^3 + a4·x4^3 + a5·x5^3)`: enumerate the 10^4 values of the left side and count each sum in a hash table, then enumerate the 10^6 values of the right side and add up the matching counts.
- An unknown cannot be 0, but both −50 and 50 are allowed.
- The answer may not fit in 32 bits: when every coefficient is 0 all 10^10 combinations are solutions.
- The absolute value of a sum is at most 5 × 50 × 50^3; if you use an array instead of a hash table, shift negative indices by an offset.
