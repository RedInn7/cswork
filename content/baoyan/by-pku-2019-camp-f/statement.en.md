# The Frog King Crosses
A row of n lily pads runs from left to right. On them sit exactly one frog king and some small frogs (possibly none), at most one frog per pad. `A` is the king, `B` a small frog and `.` an empty pad.

The king starts on the leftmost pad and wants to reach the rightmost pad. Each action is one of the following four:

1. The pad just right of the king holds a small frog and there is an empty pad somewhere to the king's right: the king jumps to the first empty pad on its right.
2. The pad just left of the king holds a small frog and there is an empty pad somewhere to the king's left: the king jumps to the first empty pad on its left.
3. The pad just right of some small frog is empty: that frog moves onto it.
4. The pad just left of some small frog is empty: that frog moves onto it.

The king cannot simply step onto a neighbouring empty pad; it only moves by jumping over small frogs as described. Nobody may leave the row. With any number of actions, can the king end up on the rightmost pad?

## Input
There are several data sets, at most 1000.
Each has a line with an integer n (2 ≤ n ≤ 10), then a line with a string of length n giving the pads from left to right. It contains only `A`, `B` and `.`, its first character is `A`, and that is the only `A` in it.
The last line is a single 0 that marks the end of the input and must not be processed.

## Output
For each data set print one line: `Y` if the king can reach the rightmost pad, otherwise `N`.

## Sample explanation
First data set, `A.B..B`, one way to do it (the row after each action):
`AB...B` (a small frog moves left) → `.BA..B` (the king jumps right) → `.BA.B.` → `.BAB..` (the right frog moves left twice) → `.B.BA.` (the king jumps right) → `..BBA.` (the left frog moves right) → `.ABB..` (the king jumps left over both frogs) → `.AB.B.` (the right frog moves right) → `..BAB.` (the king jumps right) → `..B.BA` (the king jumps right again, onto the last pad).
Second data set, `A.B...`: there is one small frog. After the king jumps over it, every later jump only takes the king back and forth across that same frog, never to the last pad.
Third data set: there is no empty pad, so nobody can move.
Fourth data set: there is no small frog, so the king can never jump.

## Hints
- With n at most 10 there are few positions, so run a breadth-first or depth-first search over the whole row.
- A state is the string of length n. Generate every string the four actions can produce and keep a set of visited states.
- The king may jump over several small frogs in a row; it lands on the first empty pad in that direction.
- The king cannot walk one pad at a time. When no small frog is next to it, a small frog has to be moved over first.
- Jumping left is needed too: in sample 1 the king goes back so that both small frogs line up on its right again.
- The same position may appear in several data sets, so cache the results.
