# Tickets in Sections
A railway line has N stations numbered 1 to N starting from the first station. A direct ticket between two stations is priced only by the distance X between them:

- C1 when 0 < X ≤ L1;
- C2 when L1 < X ≤ L2;
- C3 when L2 < X ≤ L3.

No direct ticket exists for two stations more than L3 apart; such a trip must be split into sections with one ticket each, and every ticket starts and ends at a station. Given two stations, find the least total price of travelling between them.

## Input
The first line holds six integers L1, L2, L3, C1, C2, C3 (1 ≤ L1 < L2 < L3 ≤ 10^9, 1 ≤ C1 < C2 < C3 ≤ 10^9).
The second line holds an integer N (2 ≤ N ≤ 10000), the number of stations.
The third line holds two different integers, the numbers of the two stations; the first is not necessarily the smaller.
Each of the next N − 1 lines holds one positive integer: the distances from station 1 to stations 2, 3, ..., N in turn. They are strictly increasing, the last one is at most 10^9, and neighbouring stations are at most L3 apart.

The answer is guaranteed not to exceed 10^9.

## Output
One integer: the least total price.

## Sample explanation
The seven stations are at distances 0, 3, 7, 8, 13, 15, 23 from the start. Stations 2 and 6 are 12 apart, more than L3 = 8, so there is no direct ticket. Ride from station 2 to station 3 (distance 4, price 30) and then from station 3 to station 6 (distance 8, price 40) for 70 in total; nothing cheaper exists.

## Hints
- The two station numbers may come in decreasing order, so sort them first; riding backwards only costs more, so consider moving forward only.
- Let f[i] be the least price from the starting station to station i; f[i] is the minimum, over earlier stations j with a direct ticket to i, of f[j] plus that ticket's price.
- f never decreases with i, so for each price band only the earliest station within its distance limit matters.
- Keep one forward-only pointer per band and the whole transition is O(N); trying every j is O(N²), still acceptable for 10000 stations.
- Always riding as far as possible is wrong: a shorter ride may let the next ticket fall into a cheaper band.
