# Longest Run
Cut a string into runs: maximal blocks of one repeated character (for example `aabbba` becomes `aa`, `bbb`, `a`). Find the longest run and print its character and its length. If several runs share the greatest length, take the leftmost of them.

## Input
One line: a string of 1 to 199 visible ASCII characters with no spaces, tabs or other whitespace. Letters are case-sensitive.

## Output
One line: the character of the longest run and the length of that run, separated by one space.

## Sample explanation
The sample splits into `aaaaa`, `d`, `bbbbb`, `ccccccc`, `dddddddddd`, of lengths 5, 1, 5, 7 and 10. The longest is the final run of 10 `d`.

## Hints
- Scan from left to right keeping the character and length of the current run: an equal next character adds 1, a different one restarts the length at 1.
- Compare the current length with the best after every character, so the last run of the string is not missed.
- Update the answer only on a strictly longer run, so that among equal runs the earliest one stays.
- Count consecutive occurrences, not how often the character appears in the whole string.
