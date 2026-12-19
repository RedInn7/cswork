# Fewest Tool Bags
There are N items, and item i weighs Ci. All of them must be packed into tool bags. Every bag has capacity W, meaning the weights of the items in one bag may add up to at most W, and an item cannot be split. What is the smallest number of bags needed?

## Input
The first line holds two integers N and W (1 ≤ N ≤ 18, 1 ≤ W ≤ 10^8).
Each of the next N lines holds one integer; line i is Ci (1 ≤ Ci ≤ W).

## Output
One integer: the smallest number of bags.

## Sample explanation
In sample 1 the total weight is 2038, more than 1996, so one bag is not enough; putting 1994 and 2 in one bag and the remaining 1, 12, 29 in another shows that two bags suffice.

## Hints
- N is tiny, so search: decide for each item in turn which existing bag it goes into, or open a new bag.
- Sort the items from heavy to light before searching, so the heavy ones are fixed first and far fewer branches remain; return at once when the bags in use are no fewer than the best answer known.
- A bitmask dynamic programme also works: for every set of items store the fewest bags that hold them and, among such packings, the lightest possible load of the last bag.
- Greedy (each item into the first bag with room) is not always optimal: with W = 10 and weights 4 4 3 3 3 3 it uses 3 bags where 2 are enough.
