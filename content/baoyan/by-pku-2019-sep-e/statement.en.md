# Production and Storage
A factory is planning production for the next N weeks. In week i it costs C_i cents to produce one unit, and any number of units can be produced in a week. The factory owns a warehouse of unlimited capacity where units keep forever, but storing one unit for one week costs S cents.

In week i exactly Y_i units have to be delivered to customers. They may be produced in that week or taken from units produced earlier and kept in the warehouse. Choose how much to produce each week so that the total of production and storage costs over the N weeks is as small as possible, and print that minimum.

## Input
The first line holds two integers N and S (1 ≤ N ≤ 10000, 1 ≤ S ≤ 100).
Each of the next N lines holds two integers C_i and Y_i (1 ≤ C_i ≤ 5000, 0 ≤ Y_i ≤ 10000): the unit production cost and the delivery quantity of week i.

## Output
One integer: the minimum total cost of meeting every delivery. The answer may not fit in a 32-bit integer.

## Sample explanation
Week 1: produce 200 units and deliver them all, 88 × 200 = 17600. Week 2: produce 700 units, deliver 400 and store 300 for a week, 89 × 700 = 62300 for production and 5 × 300 = 1500 for storage. Week 3: deliver the 300 stored units (89 + 5 = 94 is cheaper than this week's 97). Week 4: produce and deliver 500 units, 91 × 500 = 45500. The total is 17600 + 62300 + 1500 + 45500 = 126900.

## Hints
- Deliveries do not interact: every unit due in week i can independently be produced in any week j not later than i, at a unit price of C_j + S × (i − j).
- Let best_i be the cheapest unit price for a delivery in week i. Then best_i = min(C_i, best_{i−1} + S), and one pass from the first week to the last is enough.
- Comparing only with the production cost of the previous week is not enough: an even earlier week may still be the best deal.
- The answer can be about 5 × 10^11, so accumulate it in a 64-bit integer.
