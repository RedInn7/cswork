# Self-Divisible Numbers
A positive integer is called self-divisible when it is divisible by the sum of its own digits. For example the digits of 21 add up to 3, and 21 is divisible by 3, so 21 is self-divisible. Given an integer n, list every self-divisible number from 10 to n (both ends included) in increasing order.

## Input
One line with an integer n (10 ≤ n < 100).

## Output
Several lines, one self-divisible number per line, in increasing order.

## Sample explanation
In sample 1, n = 47. The digit sums of 10, 12 and 18 are 1, 3 and 9, and each divides its number; the digit sum of 11 is 2, which does not divide 11, so 11 is left out. Checking up to 47 gives 12 numbers, the last being 45 (digit sum 9).

## Hints
- For a two-digit number the digit sum is tens plus ones: n // 10 + n % 10.
- Loop from 10 to n with both ends included and test each number.
- Divide the number by its digit sum, not the other way round.
