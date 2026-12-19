# The Most Mentioned Account
Posts on a forum may mention other accounts. You are given N posts in which every account has been replaced by a positive integer not above 100; each post records its sender and the accounts it mentions. The account mentioned the largest number of times is the focus account, and the data guarantees that it is unique. Find the focus account and list every sender that has mentioned it.

## Input
The first line holds an integer N (1 < N < 10000), the number of posts.
Each of the next N lines describes one post: the sender a, then the number of mentions k (0 ≤ k ≤ 20), then the k mentioned accounts b1, b2, ..., bk. Every account is an integer between 1 and 100, and neighbouring integers are separated by one space.
The k accounts mentioned in one post are pairwise different; an account may mention itself. Exactly one account has the largest number of mentions.

## Output
Two lines.
The first line is the focus account.
The second line lists all senders that mentioned it, in increasing order and separated by one space; a sender is printed once even if it mentioned the focus account in several posts.

## Sample explanation
In sample 1 account 3 is mentioned 3 times (in the posts of accounts 1, 4 and 2), accounts 4 and 2 are mentioned twice each and account 1 once, so the focus account is 3 and the senders that mentioned it are 1, 2 and 4.

## Hints
- Ids go up to 100 only, so an array of 101 counters is enough to count the mentions of every account.
- Once the focus account is known, scan the posts again and collect the senders that mention it in a set to drop repeats.
- Sort by value before printing, not as strings, otherwise 10 would come before 9.
- A post with k equal to 0 has no mentioned accounts after it; do not read too far.
