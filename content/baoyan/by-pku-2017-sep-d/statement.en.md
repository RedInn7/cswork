# Palindromic Primes with n Digits
A decimal number that reads the same forwards and backwards is a palindrome, for example 121, 1221 and 15651. Given a number of digits n, find every number with exactly n digits (no leading zero) that is both a palindrome and a prime.

## Input
One line with an integer n (1 ≤ n ≤ 9).

## Output
On the first line print how many such numbers there are.
On the second line print them in increasing order, separated by single spaces; when there are none, the second line is empty.

## Sample explanation
Every one-digit number is a palindrome, and the primes among them are 2, 3, 5 and 7: four numbers.

## Hints
- Do not test every n-digit number for being a palindrome: enumerate the first half of the digits and mirror it. There are only 90000 palindromes with 9 digits.
- For odd n the middle digit is not repeated; enumerating the first half in increasing order yields the palindromes already sorted.
- Trial division for a 9-digit number must go up to its square root (about 31623); sieve the primes in that range first and divide by those.
- A palindrome with an even number of digits is a multiple of 11, so 11 is the only prime among them.
- The trial-division loop runs while the square of the divisor is at most the number; using a strict comparison would accept squares such as 121.
