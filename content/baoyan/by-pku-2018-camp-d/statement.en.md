# Paying and Getting Change
A country issues coins of 6 values. When paying, the customer may hand over some coins and the cashier may give some back as change; both have unlimited coins of every value. The number of coins involved in settling an amount is the number handed over plus the number given back, minimised over all ways to settle it.

For example, with the values 1, 2, 5, 10, 20, 50, the amount 68 can be settled by handing over a 50 and a 20 and getting a 2 back: 3 coins, and no way uses fewer.

Given a set of values, find the minimum number of coins involved for every integer amount from 1 to 100, and print the average and the maximum of these 100 numbers.

## Input
The first line holds an integer T (1 ≤ T ≤ 100), the number of coin sets.
Each of the next T lines holds 6 distinct positive integers in increasing order, the values of one set. The first is always 1 and the last is less than 100.

## Output
T lines, one per set: the average with exactly two digits after the decimal point, one space, then the maximum as an integer.

## Sample explanation
The first set is the example above: the 100 minimum counts add up to 296, so the average is 2.96, and the costliest amount takes 5 coins.
With the second set 1, 24, 34, 39, 46, 50 we have 68 = 34 + 34, only 2 coins; the total is 252 and the maximum is 3.
For the third set the total is 280 and the maximum is 4.

## Hints
- Treat the amount settled so far as a state; adding or subtracting one coin is one step. The task becomes shortest step counts from 0 to every amount: breadth-first search.
- Intermediate amounts may exceed 100 or go negative (change first, payment later). The coins of an optimal way can be ordered so that every intermediate amount stays between -99 and 199, so searching that range is enough.
- Alternatively run an unbounded knapsack for paying, then another for giving change; here too the range of amounts must be wider than 100.
- The sum of the 100 answers is an integer and the average is that sum divided by 100, exactly two decimals; building it from integers avoids floating point trouble.
