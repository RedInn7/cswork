# Boolean Expression Evaluation
Evaluate Boolean expressions. In an expression `V` stands for true and `F` for false, `&` is AND, `|` is OR, `!` is NOT, and round brackets may be used to change the order of evaluation. Brackets come first, then `!`, then `&`, and `|` last; a `!` applies only to the single `V`, `F`, bracketed part or other negated term right after it, and several of them may appear in a row. Spaces may appear anywhere in an expression, or not at all.

## Input
The input has several lines and ends at end of file; there are at most 10 lines.
Each line is a valid Boolean expression made only of `V`, `F`, `&`, `|`, `!`, `(`, `)` and spaces. The lengths of all lines add up to at most 1000, spaces included.

## Output
For each input line print one line: `V` if the expression is true, `F` if it is false.

## Sample explanation
First line of sample 1: `( V | V )` is true, but it is then ANDed with an F, so the whole expression is false: F.
Second line: `!V` is false, but every factor of `V & V & !F & (F | V) & (!F | F | !V & V)` on the right of the `|` is true: V.
Third line: inside the brackets is `F&F | V | ...`, and the lone V already makes the OR true: V.

## Hints
- The classic way uses two stacks, one for values and one for operators; on reading a binary operator, first apply the operators on top of the stack whose priority is not lower.
- `!` is a prefix operator with one operand: push it when read, and negate once the term after it has been evaluated.
- Or write three levels of recursion by priority: an OR-expression is AND-expressions joined by `|`, an AND-expression is terms joined by `&`, and a term is `V`, `F`, a bracketed OR-expression, or `!` followed by a term.
- Skip all spaces first; do not split on spaces, because something like `F|` has none inside.
- Brackets may nest several hundred levels deep, so mind the stack depth if you recurse.
