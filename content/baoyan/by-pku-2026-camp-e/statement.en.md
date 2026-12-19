# One Restart
N tasks are waiting in a machine room, each with a data size. Tasks must be picked in increasing order of their index: you may skip tasks, but you cannot go back, and a task cannot be split. The system runs a guard program: once a task is finished, the system can afterwards only handle a data size that does not exceed the size of that task (equal is allowed). At the start the system is at full power and can handle any task.

You may restart the system once, at any moment, or not at all. A restart immediately brings the system back to full power and cancels the earlier limit. What is the largest number of tasks that can be finished?

## Input
The first line holds an integer N (2 ≤ N ≤ 1000).
The following lines hold exactly N integers in total, the data sizes of the tasks in index order, each between 1 and 1000000. These N integers may be spread over several lines with a varying count per line, separated by spaces within a line.

## Output
One integer: the largest number of tasks that can be finished.

## Sample explanation
In sample 1 the sizes are 1 5 4 3 2 10 9 8 7 6. Skip 1 and do 5 4 3 2, which is 4 tasks; restart, then do 10 9 8 7 6, which is 5 more, 9 in total. Doing all 10 is impossible: the whole sequence would have to be cut into two non-increasing pieces, and the two rises 1 5 and 2 10 cannot both be avoided with a single restart.

## Hints
- Without a restart, the finished tasks form a non-increasing subsequence (each one no larger than the one before).
- One restart means choosing a cut: take a non-increasing subsequence before the cut and another after it, and add the two lengths.
- Let f[i] be the longest non-increasing subsequence ending at task i and g[i] the longest one starting at task i; each takes one O(N^2) dynamic programme.
- The answer is the maximum of f[i] + g[j] over i < j; a running prefix maximum lets you try every cut in linear time. Remember the case with a single piece.
- Two tasks of equal size can be done one after the other: the rule is "not exceeding", not "smaller than".
- The integers may run across lines, so reading everything split on whitespace is the easiest.
