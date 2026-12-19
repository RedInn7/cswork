# Days Between Two Dates
Given a start date and an end date, find how many days pass from the start date to the end date. For example, from 1 January 2010 to 3 January 2010 is 2 days, and from a date to itself is 0 days.

Calendar rule: a year divisible by 4 is a leap year, except that a year divisible by 100 but not by 400 is not. February has 29 days in a leap year and 28 otherwise; the other months have their usual lengths.

## Input
Two lines.
The first line holds three integers: the year, month and day of the start date.
The second line holds three integers: the year, month and day of the end date.
Integers on a line are separated by one space. Years are between 1 and 3000, both dates are valid, and the end date is not earlier than the start date.

## Output
One integer: the number of days between the two dates.

## Sample explanation
2008 is divisible by 4 and not by 100, so it is a leap year. From 1 January 2008 to 1 January 2009 one whole leap year passes: 366 days.

## Hints
- Turn each date into the number of days since 1 January of year 1; the answer is the difference.
- For that, add up the whole years before it, then the whole months before it in its own year, then the day.
- A leap year depends on 4, 100 and 400 together: 1900 is not a leap year, 2000 is.
- The leap day of the current year counts only when the month is after February.
