# Largest Page Number in Dictionary Order
A booklet has pages numbered 1 to n. Write each page number as a decimal string without leading zeros and compare the n strings in dictionary order: go left to right, and the string with the larger character at the first difference is larger; if one string is a prefix of another, the longer one is larger. Find the page number whose string is the largest.

## Input
There are several data sets, at most 1000.
Each is one line with an integer n (1 ≤ n ≤ 10^6).
The last line is a single 0 that marks the end of the input and must not be processed.

## Output
For each data set print one line with one integer: the page number that is largest in dictionary order.

## Sample explanation
For n = 9 every page number has one digit, so the largest is 9.
For n = 19, the numbers 10 to 19 all start with 1 and lose to 9, so the answer is 9.
For n = 871, the best three-digit number 871 starts with 8 while 99 starts with 9 and is larger; 99 also has one more digit than 9, so the answer is 99.

## Hints
- There is no need to compare all of 1 to n: the answer is either n itself or the number made of 9s that is one digit shorter than n.
- Let n have d digits. Among numbers with the same digit count, dictionary order agrees with numeric order, so the best d-digit candidate is n.
- Among shorter numbers the best is d-1 nines; it loses only to an n that starts with d-1 nines (for n = 995 the answer is 995).
- When n has one digit there is nothing shorter, so the answer is n.
