# Converting Between Two Calendars
An ancient civilisation used two calendars side by side. Both count days from the first day of the world and both number their years from 0.

The first one, the Haab calendar, has 365 days in a year, split into 19 months. Each of the first 18 months has 20 days; their names in order are pop, no, zip, zotz, tzec, xul, yoxkin, mol, chen, yax, zac, ceh, mac, kankin, muan, pax, koyab, cumhu, and the days of a month are numbered 0 to 19. The 19th month is called uayet and has only 5 days, numbered 0 to 4.

The second one, the Tzolkin calendar, has 260 days in a year. Each day is written as a number and a name: the number cycles through 1 to 13 and the name cycles through the 20 words below, each advancing independently of the other: imix, ik, akbal, kan, chicchan, cimi, manik, lamat, muluk, ok, chuen, eb, ben, ix, mem, cib, caban, eznab, canac, ahau. So a year starts with 1 imix, 2 ik, 3 akbal, ..., 13 ben, 1 ix, 2 mem, ..., 7 ahau, 8 imix, 9 ik, ...

The first day of the world is written `0. pop 0` in Haab and `1 imix 0` in Tzolkin. Given several Haab dates, convert each of them to a Tzolkin date.

## Input
The first line holds an integer n (1 ≤ n ≤ 1000), the number of dates.
Each of the next n lines holds one Haab date in the form `day. month year`: the day number within the month immediately followed by a period, then the month name and the year, with one space between the three parts. The year is a non-negative integer below 5000, and every date is valid.

## Output
Print n on the first line.
Then print n lines, one Tzolkin date per input date in the same order, in the form `number name year` with one space between the three parts.

## Sample explanation
`10. zac 0`: zac is the 11th month, so 10 full months (200 days) come before it, plus 10 days within the month: this day is 210 days after the first day. 210 mod 13 is 2, so the number is 3; 210 mod 20 is 10, so the name is the 11th word, chuen; 210 is below 260, so the year is 0.
`10. zac 1995`: it is 1995 × 365 + 210 = 728385 days after the first day, which is 2801 times 260 plus 125; 125 mod 13 is 8, so the number is 9; 125 mod 20 is 5, so the name is cimi.

## Hints
- First turn the Haab date into the number of days since the first day: year × 365 + month index × 20 + day, with the month index counted from 0.
- Call that count d. The Tzolkin year is d divided by 260 rounded down, the number is d mod 13 plus 1, and the name is word number d mod 20, counted from 0.
- The day number is followed by a period that has to be stripped when reading.
- Do not forget to print the number of dates on the first line.
