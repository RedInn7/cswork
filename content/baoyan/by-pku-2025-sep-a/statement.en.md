# Round-Robin Representative
A lab has to send one person to a table tennis tournament. To be fair, its n students played a single round robin: every two of them met in exactly one best-of-five match. You are given an n × n table in which the number in row i, column j is how many games student i won in the match against student j. The student who won the most matches is chosen; if several are tied, the one with the smallest number is chosen. Students are numbered from 1. Find the chosen student.

## Input
The first line holds an integer n (2 ≤ n ≤ 100).
Each of the next n lines holds n integers, each one of 0, 1, 2, 3. For i ≠ j, exactly one of the two numbers at row i, column j and at row j, column i is 3 (that side won the match) and the other is less than 3. The numbers on the diagonal are all 0.

## Output
One integer: the number of the chosen student.

## Sample explanation
In sample 1, student 4 won all 3 matches, student 2 won 2, student 1 won 1 and student 3 won none, so student 4 is chosen.

## Hints
- The number of 3s in a row is the number of matches that student won.
- Matches won are compared, not games won: a match lost 2 to 3 brings 2 games but is not a win.
- On a tie take the smallest number: scan upwards and update the answer only when strictly larger.
