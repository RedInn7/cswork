# A Two-Day Course
The course of a street race consists of junctions and one-way streets. The junctions are numbered 0 to N; junction 0 is the start and junction N is the finish. Racers may only follow the streets in their direction, and at every junction they may take any street that leaves it.

A course is well-formed when three things hold: every junction can be reached from the start; the finish can be reached from every junction; no street leaves the finish.

You are given a well-formed course and have to answer two questions.

Question one: a racer need not visit every junction, but some junctions cannot be avoided. A junction other than the start and the finish that every racer must pass is called unavoidable. Find all unavoidable junctions.

Question two: the race is to be held on two days by dividing the course into two: the first day runs from junction 0 to some junction S, the second day from S to junction N. Junction S is called a splitting junction when S is neither the start nor the finish; every junction and every street of the original course is assigned to these two courses so that they share no street and share no junction except S; and both courses are well-formed (the first with start 0 and finish S, the second with start S and finish N). Find all splitting junctions.

## Input
There are N + 1 lines. The first N lines describe the streets leaving junctions 0, 1, ..., N − 1 in this order: each line lists the junctions those streets lead to and then ends with −2. Line N + 1 holds the single number −1, which ends the input.
The number of junctions N + 1 is at least 2 and at most 50, and there are at most 100 streets. There is at most one street from a given junction to a given junction; a street may lead from a junction back to itself. The input is guaranteed to be a well-formed course.

## Output
Two lines. The first holds the number of unavoidable junctions followed by their numbers in increasing order; the second holds the number of splitting junctions followed by their numbers in increasing order. Numbers on a line are separated by single spaces.

## Sample explanation
The sample has 10 junctions, 0 to 9. Without junction 3 the start reaches only 1 and 2 and never 9, so 3 is unavoidable; the same goes for 6. Every other junction can be bypassed, for instance 3 → 5 → 6 avoids 4. The first line is therefore 2 3 6.
Cutting at 3: junctions 0, 1, 2 appear only on the first day and 4 to 9 only on the second, and both courses are well-formed, so 3 is a splitting junction. Junction 6 is unavoidable, but junction 8, which comes after 6, has a street back to 5, and 5 is reachable before 6; junction 5 would have to belong to both days, so 6 is not a splitting junction. The second line is 1 3.

## Hints
- Unavoidable junctions: remove each inner junction in turn and search from the start; if the finish is out of reach, that junction is unavoidable.
- A splitting junction is always unavoidable, so only the unavoidable ones need a second test.
- For an unavoidable junction S let A be the junctions reachable from the start without passing S, and B the junctions reachable from S. S is a splitting junction exactly when A and B have no junction in common (other than S itself).
- Do not rely on the numbering: a street from a smaller number to a larger one does not mean "forward", and the course may contain cycles.
- Read each line up to its −2 and stop at −1; the number of lines read is N.
