# Sorting Cards with Two Passes of Queues
Each card is written as two characters XY: X is the suit, one of A, B, C, D, and Y is the rank, from 1 to 9. Cards are compared by suit first (A < B < C < D) and by rank when the suits are equal. The same card may appear more than once.

Sort n cards into increasing order using only queues, in two passes:

Pass one: prepare 9 queues numbered 1 to 9. In input order, append each card to the queue whose number equals its rank. When all cards are placed, take the cards out queue by queue from queue 1 to queue 9 and join them into a new sequence.

Pass two: prepare 4 queues labelled A to D. In the order of the new sequence, append each card to the queue labelled with its suit. When all cards are placed, take the cards out queue by queue from queue A to queue D; this is the sorted result.

Print the content of every queue in both passes, and the final result.

## Input
The first line holds an integer n (1 ≤ n ≤ 100).
The second line holds n cards separated by spaces.

## Output
14 lines in total.
The first 9 lines show the queues after all cards are placed in pass one: line k starts with `Queuek:` (k from 1 to 9), followed directly by the cards in that queue in the order they entered, separated by spaces; for an empty queue nothing follows the colon.
The next 4 lines show the queues after all cards are placed in pass two, starting with `QueueA:`, `QueueB:`, `QueueC:` and `QueueD:`, in the same style.
The last line holds all n cards in sorted order, separated by spaces.

## Sample explanation
In sample 1, pass one splits by rank: among the cards of rank 3, C3 arrives before D3, so Queue3 is C3 D3; the queue of rank 5 is C5 B5 and the queue of rank 8 is D8 B8. Taking queues 1 to 9 in turn gives A1 C3 D3 C5 B5 A6 D8 B8. Pass two splits by suit: A1 and A6 go to QueueA, B5 and B8 to QueueB, and so on. Since ranks are already increasing after pass one, each suit queue is ordered by rank, and the final sequence is A1 A6 B5 B8 C3 C5 D3 D8.

## Hints
- This is radix sort: distribute and collect by the minor key (rank) first, then by the major key (suit).
- Pass two works on the sequence collected from pass one, not on the original input order.
- A queue is first in, first out: cards keep their arrival order inside a queue, so do not sort them again.
- The line of an empty queue is just `Queuek:` with nothing after it.
- There is no space between the colon and the first card.
