# Knight-Move Links
Two players play a connection game on grid paper. Pegs go on the points (x, y) whose coordinates are integers from 0 to N. Black moves first, and the players take turns putting a peg of their own colour on a free point.

- Black's end lines are the edges x = 0 and x = N, and White's end lines are the edges y = 0 and y = N. Nobody may put a peg on the opponent's end lines (the four corners lie on end lines of both players, so nobody can use them).
- After a peg is placed, look at every peg of the same colour that is a knight's move away (one coordinate differs by 2 and the other by 1). For each of them, the segment joining the two pegs is drawn if it touches no segment already on the board, of either colour; otherwise it is not drawn, and it is never added later. Two segments that meet only at a common endpoint do not count as touching.
- A player wins as soon as their own segments connect their two end lines, that is, a chain of their segments joined end to end leads from a peg on one end line to a peg on the other. The move that does this is a winning move.

Given the moves of a game from its start, decide whether the last move is a winning move.

## Input
There are between 1 and 20 data sets.
Each starts with a line holding two integers N and M (4 ≤ N ≤ 20, 5 ≤ M ≤ 249, M is odd): the largest coordinate and the number of moves. Then come M pairs of integers x y, the positions of the moves in order, with one or more pairs per line and all numbers separated by spaces. Moves 1, 3, 5, ... are Black's, so the last move is always Black's.
Every move is legal (on a free point and not on the opponent's end lines), and no move before the last one is a winning move.
The last line is `0 0`, which marks the end of the input and must not be processed.

## Output
For each data set print one line: `yes` if the last move is a winning move, otherwise `no`.

## Sample explanation
First data set: after four moves Black has pegs at (0, 2) and (4, 2) and White at (2, 4) and (3, 2). The two white pegs are a knight's move apart, so the segment (3, 2)–(2, 4) was drawn on White's second move. Black's fifth move is (2, 3): its segment to (0, 2) can be drawn, but its segment to (4, 2) would cross the white one and is not drawn. Black reaches only the x = 0 side, so this is not a winning move.
Second data set: Black plays (2, 1) instead. Its segments to (0, 2) and (4, 2) both avoid the white segment, the two end lines are connected, and the move wins.
Third data set: the last move (2, 4) links to both (0, 3) and (3, 2), and (3, 2)–(5, 3)–(7, 2) was already in place, so (0, 3)–(2, 4)–(3, 2)–(5, 3)–(7, 2) runs from x = 0 to x = 7 and Black wins.

## Hints
- A knight-move segment has no grid point strictly between its ends, so two different such segments either meet only at a common endpoint or cross properly in their interiors; an endpoint never lies in the middle of another segment.
- Test crossing with cross products: AB and CD cross exactly when C and D are strictly on opposite sides of AB and A and B are strictly on opposite sides of CD. Integers are enough.
- Simulate the moves in order: whether a segment is drawn depends on the segments present at that moment, and a segment that was blocked is never drawn afterwards.
- A player's own segments block their new segments too, not only the opponent's.
- Keep Black's connectivity with a union-find or one search, and at the end check whether some connected group has pegs on both x = 0 and x = N.
