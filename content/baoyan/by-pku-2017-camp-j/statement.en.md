# Chests on the Treasure Map
A pirate's treasure map is divided into h rows and w columns of square sections, and each section holds at most one buried chest. Every section shows one of three kinds of characters:

- `.`: the section is sea, not part of the island, and certainly holds no chest;
- `*`: the section is part of the island and carries no further information;
- `0` to `9`: the section is part of the island, and the digit is the number of chests buried in the 3×3 area centred on it (the section itself and its 8 neighbours; anything outside the map does not count).

Any island section, including one that shows a digit, may hold a chest. The map alone does not tell where the chests are, nor even how many there are, but the smallest possible total number of chests on the island can be worked out. Find that minimum.

The map is guaranteed not to contradict itself: at least one arrangement of chests agrees with every digit. There are at least 1 and at most 15 sections with digits.

## Input
The input holds several data sets, at least 1 and at most 10.
Each data set starts with a line holding two positive integers h and w (1 ≤ h ≤ 15, 1 ≤ w ≤ 15), followed by h lines of w characters each describing the map.
The last line is `0 0` and marks the end of the input.

## Output
For each data set print one line with one integer: the smallest possible total number of chests.

## Sample explanation
The second data set has three 2s. In the area of the top 2 (row 1) the island sections are itself, the sections to its left and right, and the `*` of row 2; none of them lies in another digit's area, so 2 chests must go here. The area of the middle 2 (row 4) holds the `*` of row 3, itself and the `*` of row 5; the area of the bottom 2 (row 6) holds the `*` of row 5, itself and the sections to its left and right. The `*` of row 5 counts for both of the last two digits: with one chest there, the middle 2 and the bottom 2 each lack just 1 more, for a total of 2 + 1 + 1 + 1 = 5.

## Hints
- Sections not next to any digit need no chest. For the others, all that matters is which digits' 3×3 areas they lie in; sections with exactly the same set are interchangeable, so you only decide how many of each kind hold a chest.
- There are at most 15 digit sections. Decide the kinds one after another and use "how many chests each digit still lacks" as the state of a memoised search or dynamic programme; only the digits not yet finished vary in the state.
- The order matters a lot: handle the kinds touching one digit consecutively so that few digits are half done at any moment, which keeps the number of states small. Enumerating the surroundings of the digits one by one with pruning also works.
