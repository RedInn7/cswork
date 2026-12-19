# Expand the Repeat Encoding
A string of lowercase letters has been written in a shorter form: a repeated stretch is written as `k[part]`, meaning that the content of the square brackets is repeated k times, where k is a positive integer. The same notation may appear again inside the brackets, so groups can be nested. Given the shortened string, restore the original one.

## Input
One line with a string of length n (1 ≤ n ≤ 500) made of lowercase letters, digits and square brackets, without spaces.
The input is well formed: digits are used only for repeat counts k (0 < k < 20, no leading zeros), every k is followed at once by a matched pair of brackets with non-empty content, and forms such as `3a`, `2[b` or `2[4]` never occur.
The restored string has length between 1 and 1500.

## Output
One line: the restored original string.

## Sample explanation
Sample 1: `3[abc]` expands to abcabcabc, `1[o]` to o and `2[n]` to nn; joined in order they give abcabcabconn.
Sample 2: the inner group goes first, `2[c]` is cc, so `a2[c]` is acc, and repeating it 3 times gives accaccacc.

## Hints
- Simulate with a stack: on `[` push the string built so far together with the repeat count of this bracket, then start again from an empty string.
- On `]` pop, repeat the current string that many times and append it to the popped string.
- A repeat count may have two digits, so join consecutive digits into one integer.
- A recursive parser works too: after reading a number, recurse into the bracket that follows; nesting can be more than a hundred levels deep, so mind the recursion depth.
