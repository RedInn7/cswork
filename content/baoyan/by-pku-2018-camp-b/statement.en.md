# The Earliest Longest Palindrome
A string that reads the same forwards and backwards is a palindrome; a single character is one too. You are given several strings. For each, find its longest palindromic substring (a substring is a contiguous piece). If several palindromic substrings share the greatest length, take the one that starts furthest to the left.

## Input
The first line holds an integer n (1 ≤ n < 20), the number of strings.
Each of the next n lines holds one string of length 1 to 100 made of English letters and digits only, with no spaces. Upper and lower case are different characters.

## Output
n lines; line i holds the required palindromic substring of string i.

## Sample explanation
In `ab` the longest palindromes have length 1: both `a` and `b`, and `a` is further left.
In `babadec` the palindromes of length 3 are `bab` and `aba`; `bab` starts earlier.
In `scdedcd` the longest palindrome is `cdedc`, of length 5.

## Hints
- With length at most 100, expanding from every centre is plenty: at most ten thousand comparisons per string.
- There are two kinds of centre: on a character (odd length) and between two characters (even length). Try both.
- Scan the centres left to right and replace the answer only for a strictly longer palindrome; on equal lengths the leftmost one then stays.
- Or enumerate length from long to short and start from left to right: the first substring that is a palindrome is the answer.
