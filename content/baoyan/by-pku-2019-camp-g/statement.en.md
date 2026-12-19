# Rebuild the Tree from Fallen Leaves
A binary search tree stores one capital letter in each node, and all letters are different: every letter in the left subtree of a node is smaller than the node's letter, and every letter in its right subtree is larger.

The following step is repeated until the tree is empty: remove all current leaves (nodes without children) at once and write the removed letters on one line in alphabetical order.

Given only the lines written this way, rebuild the original tree and print its preorder traversal (root, then left subtree, then right subtree). The tree is uniquely determined.

## Input
There are several data sets, at most 100.
A data set consists of lines of capital letters in the order of removal; each line holds all leaves removed in one step, in increasing order. A letter appears at most once in a data set, so a tree has at most 26 nodes.
Consecutive data sets are separated by a line holding only `*`, and the last data set is followed by a line holding only `$`. The input has no spaces and no empty lines.

## Output
For each data set print one line: the preorder traversal of the tree, with no spaces between letters.

## Sample explanation
In the first data set the last removed letter K is the root. G and Q, removed just before it, are the left and right children of K. Before them come C and M: C is smaller than K and than G, so it hangs to the left of G; M is larger than K and smaller than Q, so it hangs to the left of Q. The first line B, D, H, P, Y is placed the same way, and the preorder traversal of the result is KGCBDHQMPY.
In the second data set the root is B with children A and C, and the preorder traversal is BAC.

## Hints
- The last line always has a single letter, the root; the later a node is removed, the closer it is to the root.
- A parent is always removed after its children, so read the lines in reverse, starting from the last, and insert the letters one by one with the usual binary search tree insertion: that rebuilds the tree.
- Letters on the same line are never ancestor and descendant of each other, so their order of insertion does not matter.
- Once the tree is built, print the preorder traversal recursively.
