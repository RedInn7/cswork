# Pre-order Plus Post-order
In an m-ary tree every node has m child slots numbered from left to right, and each slot is either empty or holds a subtree. Two trees are different as soon as some child of some node sits in a different slot: in a binary tree, a node with only a left child and a node with only a right child give two different trees.

A pre-order traversal visits the root and then the subtrees of the children from the leftmost slot to the rightmost. A post-order traversal visits those subtrees in the same order and the root last. The two traversals together usually do not fix the tree. For a binary tree with pre-order `abc` and post-order `cba`, the only child b of a may be left or right, and so may the only child c of b, so 4 trees fit.

Given m, the pre-order traversal s1 and the post-order traversal s2 of an m-ary tree, count the different m-ary trees that have both traversals.

## Input
The input holds several data sets, at least 1 and at most 100.
Each data set is one line of the form `m s1 s2` with single spaces between the three items: m is an integer (1 ≤ m ≤ 20); s1 and s2 are strings of lowercase letters of the same length k, between 1 and 26, each made of the first k letters of the alphabet used once. Every letter names one node.
A final line holding a single 0 ends the input and is not processed.
Every data set has at least one matching tree, and its answer is at most 2147483647.

## Output
For each data set print one line with one integer: the number of matching trees.

## Sample explanation
The first set is the example above, with answer 4.
In the second set a has two children b and c, which fill both slots of a binary tree: 1 tree.
The third set has the same shape, but b and c take 2 of 10 slots with b to the left of c: C(10, 2) = 45 ways.
In the fourth set a has 3 children b, c, d, b has 1 child e, e has 2 children and c has 4 children, so the answer is C(13, 3) × C(13, 1) × C(13, 2) × C(13, 4) = 207352860.

## Hints
- The two traversals already fix who is whose child and the left-to-right order of the children. Only the slot of each child among the m slots is free.
- A node with c children chooses c of its m slots and fills them in the fixed order: C(m, c) ways. Nodes are independent, so the answer is the product of C(m, c) over all nodes.
- Finding the children: the letter after the root in the pre-order is the first child, and its position in the post-order gives the size of its subtree. Skip that many letters and the next letter is the second child, and so on; then recurse into each subtree.
- The order of the children is fixed, so use combinations, not permutations.
- The answer is at most 2147483647, but the running product may overflow a 32-bit integer; 64 bits are safer.
