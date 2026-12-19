# Reading the Dice
A photo of several dice on a table has been reduced to a character picture with three kinds of pixels: `.` is the table, `*` is the face of a die and `X` is part of a dot on a die.

Two pixels are adjacent only when they share an edge; touching at a corner does not count. Group all non-background pixels (`*` and `X`) into maximal connected blocks: each block is one die. Inside a die, look at the `X` pixels alone: each maximal connected block of them is one dot, so a dot may consist of several `X` pixels.

Read off the number of dots on every die in every photo.

## Input
The input holds several photos, at most 20.
Each photo starts with a line of two integers w and h (5 ≤ w, h ≤ 50), its width and height. Then come h lines of w characters each, every one of them `.`, `*` or `X`. Each photo shows at least one die, and every die has between 1 and 6 dots. Dice may differ in size and need not be square.
The last line is `0 0`; it ends the input and is not a photo.

## Output
For photo k (counting from 1) print two lines: first `Throw k`, then the dot counts of all dice in that photo in increasing order, separated by single spaces. Print an empty line after each photo.

## Sample explanation
There are four dice. The upper left one has two `X` pixels that are not adjacent: 2 dots. In the upper middle one the two `X` pixels are stacked vertically and form a single dot: 1 dot. The lower left one has two separate `X` pixels: 2 dots. The lower right one has four `X` pixels, none adjacent: 4 dots. Sorted: 1 2 2 4.

## Hints
- There are two levels of connected blocks: the outer search treats `*` and `X` alike to find a die, the inner one runs on `X` only to count dots.
- One way: flood each block of `X`, repaint it as `*` and credit one dot to its die. Another: label every pixel with its die first, then count the blocks of `X`.
- Adjacency is up, down, left and right only: two `X` pixels touching diagonally are two dots, and two blocks touching diagonally are two dice.
- A photo can be 50 by 50 and one die may have over a thousand pixels, so mind the recursion depth; a queue or an explicit stack is safer.
- Remember to sort, and to number the photos 1, 2, 3 and so on.
