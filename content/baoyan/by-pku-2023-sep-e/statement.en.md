# Valid Pop Sequences
A string x consists of English letters (upper and lower case) and digits, and no character appears in it twice. The characters of x are pushed onto a stack from left to right: a character on the left always enters before one on the right, but the top of the stack may be popped at any moment, and in the end every character must be popped. The characters written in the order they leave the stack form a pop sequence of x.

You are then given several strings. For each one, decide whether it is a pop sequence of x.

## Input
The first line holds the string x, of length 1 to 62.
It is followed by at least 1 and at most 50 lines, each holding one string to test, made of English letters and digits, of length 1 to 100. Read until the end of input.
A tested string need not have the same length as x, and it may contain characters that are not in x or repeat a character. Letters are case-sensitive, and no line contains spaces.

## Output
For every string after the first line print one line: `YES` if it is a pop sequence of x, and `NO` otherwise.

## Sample explanation
Here x = abc.
abc: pop each character right after pushing it, so it is possible.
bca: push a and b, pop b; push c, pop c; finally pop a. Possible.
cab: c leaves first, so a and b are both still on the stack with b above a, and a cannot leave before b. Impossible.

## Hints
- Simulate with a stack: for each character of the tested string, keep pushing the characters of x that have not entered yet until it is on top; if x runs out and it still is not on top, the answer is NO.
- Compare the lengths first: a pop sequence has exactly the length of x, otherwise print NO.
- Start again from an empty stack for every tested string.
