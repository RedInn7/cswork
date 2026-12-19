# The Fraction Just Below
You are given three positive integers N, A and B. Among all fractions in lowest terms whose denominator is at most N, find the largest one that is strictly less than A/B.

## Input
One line with three positive integers N, A and B separated by single spaces, where 1 ≤ A < B < N ≤ 1000.

## Output
One line with two positive integers separated by a space: the numerator and the denominator of the answer. The fraction must be in lowest terms.

## Sample explanation
7/13 ≈ 0.53846. Among fractions with denominator at most 100, 50/93 ≈ 0.53763 is the largest one below it, and it is already in lowest terms, so the output is 50 93.

## Hints
- Try every denominator q = 1…N: for a fixed q the largest numerator that stays below A/B is (A·q − 1) divided by B, rounded down.
- Compare two fractions by cross-multiplying instead of using floating point, which avoids precision trouble.
- Strictly less is required: A/B itself, or any fraction equal to it, does not count.
- Several denominators can give the same value, so reduce before printing, or update the answer only on a strictly larger value.
