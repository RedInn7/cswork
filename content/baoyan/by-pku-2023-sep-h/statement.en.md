# Dynamic Declaration Language
DDL is a very simple language whose variables are declared while the program runs. A variable name is a single English letter and is case-sensitive (x and X are two variables); a value is an integer between −9999 and 9999. A program has one statement per line, lines are numbered from 1, and execution starts at line 1. There are five kinds of statements:

1. `Dcl <variable>`: a declaration. Executed correctly, it allocates the variable and sets its value to 0.
2. `<variable> = <constant>`: an assignment; the constant is an integer between 0 and 9999.
3. `Goto <line>`: jump to the given line unconditionally. `Goto <variable> <line>`: executed correctly, jump to the given line if the value of the variable is greater than 0, and go on with the next line otherwise.
4. `Inc <variable>` and `Dec <variable>`: executed correctly, add 1 to or subtract 1 from the variable.
5. `End`: stop the program.

The keywords Dcl, Goto, Inc, Dec and End are case-insensitive. Unless a jump happens, execution continues with the next line.

Two kinds of errors can occur. Each time one occurs, a line "line-number error-code" (separated by one space) is printed, where the line number is that of the offending statement, and execution continues with the next line:

- Error code 1 (repeated declaration): executing `Dcl x` is an error if this is not the first time a declaration of x is executed and x has not been referenced at all since the previous time `Dcl x` was executed. A reference is an appearance of x in an assignment, a Goto with a variable, an Inc or a Dec. The erroneous declaration has no effect: an earlier correctly executed declaration of x stays valid and the value is unchanged.
- Error code 2 (undeclared reference): executing an assignment, a Goto with a variable, an Inc or a Dec is an error if no declaration of that variable has been executed correctly before. The statement has no effect (a Goto with a variable does not jump).

Simulate each program and print all the error messages it produces.

## Input
The first line holds an integer N (1 ≤ N ≤ 20), the number of programs.
Each program starts with a line holding its number of statements, between 1 and 100, followed by one statement per line. There are no empty lines between programs or between statements.
Neighbouring tokens on a line (keywords, variables, `=`, constants, line numbers) are separated by at least one space, and a line may have extra spaces at its beginning or end. There are no tab characters.
The programs have no syntax errors, every Goto line number lies within the program, every program eventually reaches an End statement and stops, and no value ever leaves the allowed range. Each program executes at most 20000 statements in total.

## Output
For each program print one line with its number (starting from 1), then its error messages in the order they are produced, one per line. A program without errors prints only its number.

## Sample explanation
Program 1: line 1 declares X and line 2 references it, so declaring X again on line 3 is legal. There are no errors and only the number 1 is printed.
Program 2: after line 2 the value of X is 1, so line 3 jumps to line 5 and skips the declaration of Y on line 4; the assignment to Y on line 5 gives "5 2". Line 6 declares X legally (X was referenced since its last declaration); line 7 declares X again right away with no reference in between, giving "7 1". On line 8 Y is still undeclared, giving "8 2".

## Hints
- Keep three things per variable: whether it has been declared correctly, its current value, and whether it has been referenced since the last executed declaration.
- Normalise the case of keywords before comparing them, but never change the case of a variable name.
- Splitting each line on whitespace takes care of the extra spaces; an assignment is recognised by its second token being `=`.
- A declaration that is jumped over was never executed; a declaration inside a loop is executed again on every round and may report an error every time.
- A legal re-declaration resets the value to 0, which can change where a later conditional jump goes.
