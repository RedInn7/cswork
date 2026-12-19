# The Newcomer's Match
A fighting club admits members only. Every member has a distinct id and a strength, both positive integers, and no two members have the same strength. When the club opens its only member is the founder, with id 1 and strength 1000000000.

Newcomers then join one after another. On joining, a newcomer fights one match against somebody who is already a member, chosen as follows: the member whose strength is closest to the newcomer's own; if two members are equally close (one stronger, one weaker), the weaker one. After the match the newcomer is a full member and later newcomers may pick him.

Given the newcomers in the order they join, report the two sides of every match in that order.

## Input
The first line holds an integer n (1 ≤ n ≤ 80000), the number of newcomers.
Each of the next n lines describes one newcomer, in joining order: two integers, his id and his strength. Ids lie between 2 and 1000000000 and strengths between 1 and 999999999; all ids are distinct and all strengths are distinct.

## Output
n lines. Line i holds the ids of the two sides of the i-th newcomer's match: the newcomer's id first, then the opponent's id, separated by one space.

## Sample explanation
When member 2 joins, only the founder is there, so the opponent is 1.
Member 3 has strength 3; the club holds member 1 with strength 1000000000 and member 2 with strength 1, and member 2 is closer.
Member 4 has strength 2; member 2 (strength 1) and member 3 (strength 3) are both 1 away, so the rule picks the weaker one, member 2.

## Hints
- Keep the members ordered by strength; a newcomer only needs to look at the member just below him (the strongest of the weaker ones) and the member just above him (the weakest of the stronger ones).
- In C++ a std::map or std::set with lower_bound gives O(log n) per lookup and insertion.
- When nobody is weaker, take the member above; the founder is stronger than every newcomer, so that member always exists.
- On a tie choose the weaker member, so be careful whether the comparison is "less than or equal" or "less than".
- An offline alternative: sort everybody by strength into a doubly linked list, then handle the newcomers in reverse joining order, each time reading the two list neighbours and unlinking the newcomer.
