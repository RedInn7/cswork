# Area and Perimeter of a Lesion
A grey-scale scan is an N×N grid of pixels, each an integer between 0 and 255. A pixel whose value is at most 50 belongs to the lesion; every other pixel does not. The image is guaranteed to contain at least one lesion pixel.

The area of the lesion is the number of lesion pixels. A lesion pixel is an edge pixel if it lies on the outermost ring of the image, or if at least one of its four neighbours (up, down, left, right) is not a lesion pixel. The perimeter of the lesion is the number of edge pixels.

Find the area and the perimeter.

## Input
The first line holds an integer N (1 ≤ N ≤ 100).
Each of the next N lines holds N integers separated by spaces, the values of one row of the image, each between 0 and 255.

## Output
One line with two integers, the area and then the perimeter, separated by one space.

## Sample explanation
Nine pixels have a value of at most 50, so the area is 9. Only the 49 in row 3, column 4 is surrounded by lesion pixels on all four sides; each of the other 8 touches a non-lesion pixel on some side (or lies on the outer ring), so the perimeter is 8.

## Hints
- Go through the pixels one by one: first check that the pixel is in the lesion, then look in the four directions.
- A neighbour outside the image also counts as exposed: test the indices first, or pad the image with a ring of values above 50.
- The perimeter counts pixels, not exposed sides: a pixel exposed on two or three sides is still counted once.
- The test is "at most 50": a pixel of exactly 50 belongs to the lesion.
