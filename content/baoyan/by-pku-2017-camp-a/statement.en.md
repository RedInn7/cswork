# Primes Between Two Numbers
Given two positive integers X and Y, count the primes from the smaller one to the larger one, both ends included. The order of the two numbers is not guaranteed: X may be greater than Y.

## Input
One line with two integers X and Y (1 ≤ X, Y ≤ 100000).

## Output
One integer: the number of primes between X and Y, inclusive.

## Sample explanation
The primes from 1 to 100 are 2, 3, 5, 7, ..., 97, which makes 25.

## Hints
- Put the smaller value first before counting; otherwise the loop never runs when X is greater than Y.
- 1 is not a prime, and 2 is the smallest prime.
- A sieve of Eratosthenes marks every prime up to 100000 in one pass, after which you count inside the range; trial division up to the square root is fast enough too.
