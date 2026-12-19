# Take Out the Smallest
Maintain a collection of numbers that starts empty (the same number may be put in several times) and carry out n operations in order. There are two kinds:

- `1 u`: put the integer u into the collection;
- `2`: print the smallest number in the collection and remove it; if several copies are the smallest, remove just one.

The input has several data sets, and the collection is empty at the start of each.

## Input
The first line holds an integer t (1 ≤ t ≤ 10), the number of data sets.
Each data set starts with a line holding an integer n (n ≥ 1), the number of operations; each of the next n lines is one operation in the format above, with 1 ≤ u ≤ 1000000000.
The sum of n over all data sets is at most 100000. The collection is never empty when operation 2 is carried out, and the whole input contains at least one operation 2.

## Output
For every operation 2 print one line: the number that was removed.

## Sample explanation
The first set puts in 1, 2 and 3 and then removes twice, giving 1 and 2. The second set starts again from an empty collection, puts in 5, 1 and 7 and removes 1; the 3 left over from the first set is not carried along.

## Hints
- Scanning for the minimum each time is O(n^2) and too slow for n up to 100000; a min-heap makes every operation O(log n).
- A min-heap stores a complete binary tree in an array: to insert, append and sift up; to remove, move the last element to the root and sift down.
- Clear the heap before each data set; equal numbers are separate elements and must not be merged.
