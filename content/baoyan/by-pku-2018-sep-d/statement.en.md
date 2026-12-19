# The Smallest Sum
You are given a string of n digits, each from 1 to 9. Put exactly m plus signs into the gaps between neighbouring digits, at most one per gap. This cuts the string into m + 1 pieces; each piece is read as a decimal integer and the pieces are added. Choose the gaps so that the sum is as small as possible, and print that sum.

For example, one plus sign in 1234 gives 1+234, 12+34 or 123+4, and 12+34 = 36 is the smallest.

## Input
The input holds several data sets, at least 1 and at most 15, up to the end of input.
Each data set takes two lines: the first holds an integer m (0 ≤ m ≤ 50); the second holds the digits written without spaces, each between 1 and 9, where the number of digits n satisfies 1 ≤ n ≤ 50 and m ≤ n − 1.

## Output
For every data set print one line: the smallest sum. The answer can be far beyond the range of a 64-bit integer.

## Sample explanation
First set: two plus signs in 123456 are best placed as 12+34+56 = 102.
Second set: one plus sign gives 123+456 = 579 at best.
Third set: five digits with four plus signs leave every digit alone, 1+2+3+4+5 = 15.

## Hints
- Let f[k][i] be the smallest sum for the first i digits with k plus signs and try every position j of the last plus sign: f[k][i] = min(f[k−1][j] + the number formed by digits j+1 to i), for k ≤ j < i.
- f[0][i] is the first i digits read as one number; the answer is f[m][n].
- Making the pieces nearly equal in length is not enough, since it matters where the longer piece goes: with one plus sign in 19999, 199+99 = 298 while 19+999 = 1018.
- A 50-digit number is far beyond long long, so in a language like C++ you need your own big-integer addition and comparison; compare lengths first, then digits from the most significant one.
- There are several data sets: keep reading until the input ends.
