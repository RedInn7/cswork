# Write the Prime Factorisation
Given an integer n, write it as a product of primes. The primes appear in increasing order with `*` between consecutive terms; a prime a that occurs b times is written `a^b` when b is greater than 1 and just `a` when b is 1.

## Input
One line with an integer n (2 ≤ n < 100).

## Output
One line: the factorisation of n, with no spaces.

## Sample explanation
60 = 2 × 2 × 3 × 5. The prime 2 occurs twice and becomes `2^2`, while 3 and 5 occur once each, giving `2^2*3*5`.

## Hints
- Trial-divide starting from 2: while the divisor divides, keep dividing and count; move on only when it no longer divides. Every divisor recorded this way is prime.
- You only need divisors whose square does not exceed what is left; if the remainder after the loop is greater than 1, it is the last prime factor, so do not lose it.
- Do not write `^1` for an exponent of 1; when n is prime the answer is n itself.
