# Extract and Sort the Numbers
You are given one line of text. Take every run of consecutive digit characters (a maximal run, which cannot be extended on either side) and read it as a decimal integer, ignoring leading zeros, so 09 is 9. Print all the integers in increasing order, separated by single commas. If the text has no digit at all, print 0.

## Input
One line of 1 to 300 visible ASCII characters, codes 33 to 126 (no spaces).
Every integer taken out is at most 10^9.

## Output
One line: the sorted integers separated by commas, with no spaces; 0 when there is no digit.

## Sample explanation
The runs are 1234, 345, 6781, 9, 81, 11101, 88 and 09, the last being 9. Sorted, that is 9,9,81,88,345,1234,6781,11101, with equal numbers each printed.

## Hints
- Scan left to right: on a digit, multiply the current number by 10 and add the digit; on anything else, move the number collected so far to a list. Remember the last number when the text ends with a digit.
- Sort by value, not as strings: as strings, 11101 would come before 9.
- A run can be long, such as dozens of 0s followed by a 5, and still be small; adding digit by digit never overflows, but do not judge a number by the length of its run.
- A minus sign is not part of a number: a-5 gives 5.
