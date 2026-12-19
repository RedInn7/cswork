# Assembling the Model
A model consists of N parts, each with a complexity. In one step you take any two parts and join them into a new part: if their complexities are a and b, the step takes a + b time and the new part has complexity a + b. You keep joining until a single part is left, which is the finished model. Find the smallest possible total time.

## Input
The first line holds an integer N (1 ≤ N ≤ 10000).
The second line holds N integers, the complexities of the parts, each between 1 and 10^6.

## Output
One integer: the smallest total time.

## Sample explanation
In sample 1, join 1 and 2 first for 3 time, which gives a part of complexity 3; then join it with 9 for 12 time; the total is 15. Joining 2 and 9 first would take 11 + 12 = 23, which is slower.

## Hints
- Be greedy: always join the two parts whose complexity is currently smallest. This is exactly how a Huffman tree is built.
- A newly made part goes back among the others and need not be the smallest any more, so use a min-heap (priority queue).
- Sorting once and then accumulating from small to large is wrong: for 3 3 3 3 it gives 27, while the optimum is 24.
- With a single part nothing has to be joined and the answer is 0.
- The answer can exceed the 32-bit integer range, so keep it in a 64-bit integer.
