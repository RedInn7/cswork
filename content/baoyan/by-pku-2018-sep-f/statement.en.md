# Arbitrage
A currency market lists a number of one-way exchange rates: `A r B` means that 1 unit of currency A buys r units of currency B. A direction that is not listed cannot be exchanged directly.

If you can start with 1 unit of some currency, exchange along listed rates several times, return to the same currency and hold more than 1 unit, an arbitrage exists. For example, 1 US dollar buys 0.5 British pound, 1 British pound buys 10.0 French francs and 1 French franc buys 0.21 US dollar; going round gives 0.5 × 10.0 × 0.21 = 1.05 US dollars, a 5 percent profit.

Given the table of rates, decide whether an arbitrage exists.

## Input
The input holds several test cases, at least 1 and at most 10, with one blank line between consecutive cases.
The first line of a case holds an integer n (1 ≤ n ≤ 30), the number of currencies. Each of the next n lines holds one currency name made of 1 to 20 English letters; the names are distinct.
The next line holds an integer m (0 ≤ m ≤ n × (n − 1)), the number of rates. Each of the next m lines holds a source currency name, a rate and a destination currency name, separated by single spaces. A rate is a real number between 0.01 and 100 with at most two digits after the decimal point; source and destination differ, and each direction is listed at most once.
After the last case comes a line with a single 0, which ends the input and is not a case.
The answers do not depend on rounding: multiplying every rate by 1.000001, or every rate by 0.999999, changes the answer of no case.

## Output
For every case print one line, `Case k: Yes` or `Case k: No`, where k is the number of the case starting from 1; Yes when an arbitrage exists and No otherwise.

## Sample explanation
The first case is the example above: dollar → pound → franc → dollar yields 1.05, so the answer is Yes.
The second case lists six rates, but every round trip multiplies to less than 1: dollar → pound → dollar is 0.5 × 1.99 = 0.995, dollar → pound → franc → dollar is 0.5 × 10.0 × 0.19 = 0.95, and dollar → franc → pound → dollar is 4.9 × 0.09 × 1.99 ≈ 0.878. The answer is No.

## Hints
- Treat currencies as vertices and rates as weighted directed edges; you are looking for a cycle whose weights multiply to more than 1.
- A Floyd-style pass finds the best product between every pair: d[i][j] = max(d[i][j], d[i][k] × d[k][j]), with the intermediate vertex k in the outermost loop. Afterwards an arbitrage exists exactly when some d[i][i] exceeds 1.
- Bellman-Ford works too: if a relaxation still succeeds after n − 1 rounds, such a cycle exists. The cycle need not be reachable from the first currency, so either start from every currency in turn or give every currency 1 unit at the beginning.
- Map the currency names to indices 0 to n − 1 first.
- Clear the matrix before each case; store 0 for a direction that is not listed, meaning no exchange.
