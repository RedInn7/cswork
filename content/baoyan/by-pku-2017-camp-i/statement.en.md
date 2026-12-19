# How Many Iterations
Consider a C-style loop of this form:

for (variable = A; variable != B; variable += C) statement;

The variable is first set to A; as long as it differs from B, statement runs once and then C is added to the variable, over and over. The variable is a k-bit unsigned integer with values from 0 to 2^k − 1, and all arithmetic is done modulo 2^k (going past the top wraps around to 0).

Given A, B, C and k, find how many times statement is executed, or print FOREVER if the loop never stops.

## Input
Several lines, one instance per line: four integers A, B, C, k separated by single spaces, where 1 ≤ k ≤ 32 and 0 ≤ A, B, C < 2^k.
The last line holds four zeros; it marks the end of the input and is not an instance. There are at least 1 and at most 1000 instances.

## Output
For each instance print one line: the number of times statement is executed, or the word `FOREVER`.

## Sample explanation
With k = 16 the variable is taken modulo 65536.
In the first instance the variable equals B from the start, so the body never runs.
In the second, 3 → 5 → 7 takes 2 executions.
In the third, starting from 7 and adding 2 each time, the variable has to wrap past 65535 to 1 and then reach 3: (65536 + 3 − 7) / 2 = 32766 additions.
In the fourth the variable stays odd forever and never becomes 4.

## Hints
- After x executions the variable equals (A + C·x) mod 2^k, so you need the smallest non-negative integer x with C·x ≡ B − A (mod 2^k).
- Let g = gcd(C, 2^k). If B − A is not a multiple of g there is no solution; otherwise divide both sides and the modulus by g, find the inverse of C/g with the extended Euclidean algorithm, and reduce the answer modulo 2^k / g to get the smallest one.
- With k = 32 the intermediate products exceed 32 bits and come close to the 64-bit limit, so use a wide enough integer type; handle C = 0 separately.
