# Fixing the Order Step by Step
There are n distinct objects, named by the first n uppercase letters, with some ascending order that you do not know in advance. You are given m relations of the form `A<B` (A comes before B) one after another. Read them in the given order, one at a time:

- if, right after reading some relation, the relations read so far contradict each other (for example both A<B and B<A can be derived), report the inconsistency and how many relations had been read;
- if, right after reading some relation, the relations read so far determine the order of all n letters uniquely, report that order and how many relations had been read;
- whichever of the two happens first is the verdict, and later relations no longer matter;
- if all m relations have been read with neither a contradiction nor a unique order, report that the order cannot be determined.

## Input
The input contains several instances, at most 20.
Each instance starts with a line holding two positive integers n and m (2 ≤ n ≤ 26, 1 ≤ m ≤ 1000). Each of the next m lines holds one relation made of three characters: an uppercase letter, the character `<` and a different uppercase letter, with no spaces; both letters are among the first n letters of the alphabet. The same relation may appear more than once.
The last line is `0 0` and marks the end of the input.

## Output
For each instance print one line, one of the following three:

- `Sorted sequence determined after xxx relations: yyy...y.`
- `Sorted sequence cannot be determined.`
- `Inconsistency found after xxx relations.`

Here xxx is the number of relations read when the verdict was reached and yyy...y lists the n letters in ascending order. Note the full stop at the end of every line.

## Sample explanation
First instance of sample 1: after 3 relations only A<B<C is known and the place of D is open; the 4th relation C<D fixes the order ABCD, so the count is 4 and the last two relations are not looked at.
Second instance: the 2nd relation B<A contradicts the 1st, A<B.
Third instance: a single relation among 26 letters cannot determine the order.

## Hints
- Treat each relation as a directed edge from A to B. After adding each edge run a topological sort: if it cannot finish there is a cycle, which is a contradiction.
- The order is unique exactly when every step of the topological sort has exactly one vertex of in-degree 0 to choose.
- Check right after every relation: once the order is fixed, print it, even if a later relation would contradict it.
- Within one step test for a contradiction first and uniqueness second; with n at most 26, redoing the topological sort after every edge is easily fast enough.
- Alternatively maintain the transitive closure of the relation: the order is fixed once the number of known ordered pairs reaches n(n−1)/2.
