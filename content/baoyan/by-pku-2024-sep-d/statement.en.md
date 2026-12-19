# Every Other Seat
A row in a cinema has n seats, and seat i has comfort c_i. Exactly m viewers must sit in this row, one per seat, and no two adjacent seats may both be taken. Find the largest possible total comfort of the m occupied seats.

## Input
The first line holds two integers n and m (1 ≤ n ≤ 4000, 1 ≤ m ≤ ⌈n / 2⌉, that is, m is at most n / 2 rounded up, so at most 2000).
The second line holds n integers c_1 … c_n (1 ≤ c_i ≤ 10000), the comfort of the seats in order.

## Output
One integer: the largest total comfort.

## Sample explanation
Seating 3 viewers in 5 seats with no two adjacent leaves only seats 1, 3 and 5, for a total of 1 + 3 + 2 = 6. The best seats, 5 and 4, cannot be used because the number of viewers must be exactly m.

## Hints
- Let f[i][j] be the best total with j viewers in the first i seats: leaving seat i empty gives f[i − 1][j], taking it gives f[i − 2][j − 1] + c_i; keep the larger. There are n × m states, at most 8 million.
- Exactly m viewers must sit. Positive comfort does not mean more viewers is better: in `1 5 1` two viewers get only 2, less than the single 5. Unreachable states must be minus infinity, not 0.
- Always taking the most comfortable remaining seat is wrong: in `3 4 3` with 2 viewers, taking 4 first leaves no room for the second viewer.
- That greedy can be repaired with regret: after taking seat i, merge i and its two neighbours into one new seat of comfort c_left + c_right − c_i. Taking the new seat later means giving up i for its two neighbours, exactly one more viewer. A heap and a doubly linked list make this O(n log n).
- A seat at either end has no neighbour on one side; pad both ends with a fake seat of comfort minus infinity.
