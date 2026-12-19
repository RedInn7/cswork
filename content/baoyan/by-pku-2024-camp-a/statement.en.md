# Stepped Allowance
An apprentice is paid a daily allowance that rises in stages. Stage 1 lasts 1 day and pays 1 coin on that day; stage 2 lasts 2 days and pays 2 coins a day; stage 3 lasts 3 days and pays 3 coins a day; in general stage k lasts k days, pays k coins a day, and is followed at once by stage k+1. Given a number of days n, find the total paid from day 1 to day n.

## Input
One integer n (1 ≤ n ≤ 10000), the number of days.

## Output
One integer: the total allowance of the first n days.

## Sample explanation
In sample 1, n = 6: day 1 pays 1, days 2 and 3 pay 2 each, days 4, 5 and 6 pay 3 each, so the total is 1 + 2 + 2 + 3 + 3 + 3 = 14.

## Hints
- Simulate stage by stage: stage k takes at most k days, and when fewer days are left only those are counted.
- The last stage is usually unfinished; its days are paid at the current k, not at the previous stage's rate.
- With n at most 10000, adding day by day is fast enough too.
