# Island Perimeter
A map with n rows and m columns is made of 1×1 cells, each either land (1) or sea (0). Land cells that share a side belong together; touching at a corner does not count. Everything outside the map is sea.

The map is guaranteed to hold exactly one island, meaning all land cells are connected, and the island has no lake: no sea cell is completely enclosed by land. Find the perimeter of the island.

## Input
The first line holds two integers n and m (1 ≤ n ≤ 100, 1 ≤ m ≤ 100).
Each of the next n lines holds m numbers, each 0 or 1, separated by spaces.

## Output
One line with a positive integer: the perimeter of the island.

## Sample explanation
The sample has 6 land cells with 24 sides in total. 5 pairs of land cells are vertical or horizontal neighbours, and each pair turns two sides into inner ones, so the perimeter is 24 − 2×5 = 14.

## Hints
- The perimeter is the number of cell sides with land on one side and sea or the outside of the map on the other.
- For every land cell look in the four directions: add one whenever that side is off the map or holds a 0.
- Alternatively use 4 × land cells − 2 × adjacent land pairs; each adjacent pair removes two sides.
