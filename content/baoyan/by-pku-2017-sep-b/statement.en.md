# Verify the Check Character of a Book Code
A book code is written as `x-xxx-xxxxx-x`: nine digits, three separators `-`, and one final check character. The check character is computed as follows: multiply the nine digits, from left to right, by 1, 2, ..., 9, add the products, and take the remainder modulo 11. A remainder of 10 is written as the capital letter `X`; otherwise the check character is the remainder itself.

For example, in `0-670-82162-4` we get 0×1 + 6×2 + 7×3 + 0×4 + 8×5 + 2×6 + 1×7 + 6×8 + 2×9 = 158, and 158 mod 11 = 4, so the check character is 4.

Given a book code, decide whether its check character is correct.

## Input
One line with a string of length 13, guaranteed to have the form `x-xxx-xxxxx-x`: the first three groups are digits and the last character is a digit or the capital letter `X`.

## Output
One line. Print `Right` if the check character is correct; otherwise print the whole code with the check character corrected (keep the separators).

## Sample explanation
In sample 1 the rule above gives 4, the same as the last character, so the answer is `Right`.
Sample 2 has the same nine digits, so the check character should be 4, but 0 is given; the corrected code is `0-670-82162-4`.

## Hints
- Scan the first 11 characters, skip `-`, and use a counter starting from 1 as the weight.
- When the remainder is 10 the expected check character is the character `X`; compare and print it as a character.
- When the check character is wrong, print the entire code with only the last character changed.
