# Pocket Watch Chain
A pocket watch is a dial plus a chain, and the chain is made of links of length 1 joined end to end. The dial and every link have a clasp at the left end and one at the right end. A clasp comes in two styles, `L` and `V`, so a dial or a link is one of `LL`, `LV`, `VL`, `VV` (the first letter is the style at the left end, the second the style at the right end). Neither the dial nor a link may be flipped.

You have one dial and N links. Choose K of the links (each link at most once) and join them from left to right into a chain such that:

- where two neighbouring links meet, the two clasps have the same style;
- the dial fits at either end of the chain: the style at the right end of the dial equals the style at the far left of the chain, and the style at the left end of the dial equals the style at the far right of the chain.

Writing down the two letters of each link from left to right gives a string of length 2K; two chains are different only if their strings differ. Decide whether such a chain can be made and, if so, how many different chains there are.

## Input
The input holds several data sets and ends at end of file; a test file has at most 20 of them.
The first line of a data set holds two integers N and K (1 ≤ N ≤ 40, 1 ≤ K ≤ N).
Each of the next N + 1 lines is one of `LL`, `LV`, `VL`, `VV`: the first is the dial and the other N are the links.

## Output
For each data set: if a valid chain can be made, print a line with `YES` and then a line with the number of different chains; otherwise print a single line with `NO`.

## Sample explanation
In the first data set of sample 1 the dial is LV and all 4 links must be used. The valid chains are `VLLLLVVL` and `VLLVVLLL`: their far left is V, like the right end of the dial, and their far right is L, like the left end of the dial. The output is YES and 2.
In the second data set the dial is VL, so the chain must start with L and end with V, which takes one more LV link than VL links; but both VL links must be used and there is only one LV link, so it is impossible: NO.

## Hints
- Treat L and V as two points; a chain is then a walk of K steps between them: `LL` and `VV` stay where they are, `LV` and `VL` move to the other point. The walk starts at the style of the dial's right end and finishes at the style of its left end.
- `LV` and `VL` have to alternate, so their counts are equal or differ by 1, as fixed by the start and the finish; once the counts are known their relative order is forced.
- The only freedom left is at which stops at L the `LL` links are inserted, and at which stops at V the `VV` links. Spreading a identical links over m places can be done in C(a + m - 1, a) ways.
- Enumerate how many links of each of the four kinds are used (no more than you have, K in total) and add up the ways; if the sum is 0, print NO.
- Links of the same kind are indistinguishable, so do not count their permutations more than once.
- The answer can exceed the 32-bit integer range, so keep it in a 64-bit integer.
