# Undo the Caesar Shift
An old cipher replaces every capital letter of the plain text by the letter 5 places after it in the alphabet, wrapping round from Z to A. So A becomes F, B becomes G, ..., U becomes Z, V becomes A, W becomes B, and so on up to Z, which becomes E. Characters that are not letters (spaces, punctuation, digits) stay as they are.

You are given one line of text encrypted this way. Recover the plain text.

## Input
One line of cipher text, at least 1 and at most 200 characters long. All its letters are capital English letters; the other characters may be spaces, digits or common English punctuation. The line neither starts nor ends with a space.

## Output
One line: the plain text.

## Sample explanation
Decrypting moves every letter back by 5 places: N goes back to I and S to N, so the leading NS becomes IN. Moving B back by 5 passes A and wraps to the end of the alphabet, giving W; likewise F becomes A and W becomes R, so BFW becomes WAR. The comma and the spaces are kept.

## Hints
- For a capital letter c the plain letter is (c − 'A' + 21) mod 26, added back to 'A'; adding 21 equals subtracting 5 modulo 26 and avoids a negative remainder.
- The five letters A to E wrap to the end of the alphabet and become V, W, X, Y and Z.
- The line contains spaces, so read the whole line rather than a single whitespace-delimited word.
- Only A to Z change; print every other character unchanged.
