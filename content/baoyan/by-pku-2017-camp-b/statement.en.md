# Run-Length Encoding
Run-length encoding records each maximal block of equal consecutive characters as the character together with its repeat count. For example aaabbbbcbb becomes (a,3)(b,4)(c,1)(b,2): equal characters that are separated by something else belong to different blocks.

You are given a string of English letters. First turn every uppercase letter into the matching lowercase letter, then run-length encode the result.

## Input
One line with a string of length at least 1 and at most 1000. It contains only uppercase and lowercase English letters and no spaces.

## Output
One line with the encoding: from left to right each block is written as (character,count) with the character in lowercase, the blocks are joined directly, and the line contains no spaces.

## Sample explanation
In lowercase the sample reads aaabbbbcccaaaaa: 3 a's, 4 b's, 3 c's and 5 a's. The a's at the two ends are separated, so they form two blocks.

## Hints
- Convert to lowercase before splitting into blocks; the same letter in different cases, when adjacent, is one block.
- Scan once with a counter: add one while the character equals the previous one, otherwise print the finished block and start counting again.
- Do not forget to print the last block after the loop ends.
