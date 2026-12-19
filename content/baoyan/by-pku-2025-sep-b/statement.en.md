# Subsequence Check
You are given two strings s and t. If some characters of t (possibly none) can be deleted so that the remaining characters, kept in their original order, spell exactly s, then s is a subsequence of t. For each data set decide whether s is a subsequence of t. Letters are case-sensitive.

## Input
The input holds several data sets and ends at end of file; a test file has at most 5 of them.
Each data set is one line with two strings s and t separated by a single space. Both consist of digits and upper-case and lower-case English letters only, and each has between 1 and 100000 characters.

## Output
For each data set print one line: `Yes` if s is a subsequence of t, otherwise `No`.

## Sample explanation
In the first data set of sample 1, dropping the leading sub from subsequence leaves sequence, so the answer is Yes.
In the second, compression has r and s after its p, but no o after that s, so person cannot be formed: No.
In the third, the five capitals V, E, R, D, I can be picked in order: Yes.
In the fourth, s starts with a lower-case c while t only has an upper-case C: No.

## Hints
- Keep one pointer in s and one in t: the pointer in t always moves right, and the pointer in s advances whenever the two current characters match.
- If the pointer in s reaches the end, s is a subsequence. Greedily matching the earliest occurrence never loses a possibility.
- A subsequence need not be contiguous, so do not test for a substring; comparing character counts is not enough either, because order matters.
- Letters that differ only in case are different characters.
