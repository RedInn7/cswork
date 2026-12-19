# Base Conversion
You are given a non-negative integer n written in base a; rewrite it in base b. Digits above 9 are letters: 10 to 15 are A to F. Letters in the input may be upper or lower case, even mixed inside one number; letters in the output must all be upper case.

## Input
One line with a, n and b separated by spaces. a and b are decimal integers (2 ≤ a, b ≤ 16); n is a number in base a that uses only digits valid in that base and has no extra leading zeros, and its value lies between 0 and 2147483647 (that is, 2^31 − 1).

## Output
One line: n written in base b, with upper-case letters and no extra leading zeros (print 0 when the value is 0).

## Sample explanation
In sample 1, Aab3 is a base-15 number whose four digits are 10, 10, 11 and 3, so its value is 10×15^3 + 10×15^2 + 11×15 + 3 = 36168. Dividing 36168 by 7 again and again leaves the remainders 6, 0, 3, 0, 1, 2 from the lowest digit up, so the base-7 form is 210306.

## Hints
- Work in two steps: turn n into an ordinary integer using base a, then write that integer in base b.
- Accept letters in both cases when reading digits: a and A both mean 10.
- To write in base b, keep dividing by b and collect remainders; they come out lowest digit first, so reverse them at the end.
- When the value is 0 the loop never runs, so print 0 separately.
