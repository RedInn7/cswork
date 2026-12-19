# Make 24
You are given 4 integers between 1 and 9. Using addition, subtraction, multiplication, division and any brackets, join them into one expression in which each of the 4 numbers is used exactly once, in any order you like. Operators have their usual meaning and precedence; division is real division, so intermediate results may be fractions. Decide whether the expression can be made equal to exactly 24.

## Input
The input has several lines, one data set per line: 4 integers, each between 1 and 9, separated by spaces.
The last line holds 4 zeros; it marks the end of the input and is not processed.
There is at least 1 data set and at most 1000.

## Output
For each data set print one line: `YES` if 24 can be reached, otherwise `NO`.

## Sample explanation
First set of sample 1, the numbers 5, 5, 5, 1: 5 × (5 − 1 ÷ 5) = 5 × 4.8 = 24, so the answer is YES; note the fractional intermediate result.
Second set, the numbers 1, 1, 4, 2: no combination gives 24, so the answer is NO.

## Hints
- Repeatedly pick any two of the current numbers, combine them with one operator and put the result back, which leaves one number fewer; when a single number is left, check whether it is 24.
- Subtraction and division are not commutative: for a chosen pair a, b try a − b, b − a, a ÷ b and b ÷ a.
- Division produces fractions: compute exactly with a fraction type, or use floating point and compare with 24 within a tiny tolerance; skip divisions by zero.
- This pick-two-and-merge search covers the shape (a ? b) ? (c ? d) as well; do not restrict yourself to accumulating from left to right.
- There are only a few hundred different combinations of 4 numbers, so results can be remembered and repeated queries answered from a table.
