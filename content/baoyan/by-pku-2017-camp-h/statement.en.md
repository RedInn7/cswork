# Walk and Ride
You travel from home to school on foot and by subway. You walk at 10 km/h and the subway runs at 40 km/h. On foot you can go in a straight line between any two points.

The city has several subway lines. Each line passes through a sequence of stops in order, and a train only runs in a straight line between two neighbouring stops of the same line; every line runs in both directions. You are lucky: whenever you reach a stop, a train is ready to board at once. You may get on and off any number of times and may change between lines (by walking from one stop to another, which takes no time when the two stops share the same coordinates).

Find the least number of minutes needed to get from home to school.

## Input
The first line holds four integers: the x and y coordinates of your home, then the x and y coordinates of the school.
Each following line describes one subway line: the coordinates x y of its stops in order, followed by `-1 -1` to end the line. Every line has at least two stops, there is at least one subway line, and the input goes on until end of file.
All coordinates are integers between 0 and 100000, in metres. The subway lines have at most 200 stops in total (stops of different lines with equal coordinates are counted separately).

## Output
One integer: the number of minutes of the fastest trip, rounded to the nearest integer. The tests guarantee that the fractional part of the exact answer is neither 0.5 nor extremely close to 0.5.

## Sample explanation
Walk 200 metres from home (0, 0) to the stop (0, 200), ride the first line to (5000, 200), walk 400 metres to (5000, 600), ride the second line to (10000, 600), and walk 400 metres to the school (10000, 1000).
Walking 1000 metres takes 6 minutes and riding 10000 metres takes 15 minutes, 21 minutes in total.

## Hints
- Treat home, school and every stop as vertices: join every pair with a walking edge, add a subway edge between neighbouring stops of the same line, and run a shortest-path algorithm.
- Subway edges join neighbouring stops only: where a line bends, there is no straight track between stops that are not adjacent. Break the chain at -1 -1 so that the last stop of one line is not joined to the first stop of the next.
- There are at most 202 vertices, so an O(n^2) Dijkstra is enough. You can add up metres first (walking distance times 4 plus subway distance) and convert to minutes and round once at the end.
