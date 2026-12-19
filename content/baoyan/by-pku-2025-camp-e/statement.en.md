# Simplify an Absolute Path
You are given a Unix-style absolute path that starts with `/` and points to a file or a directory. Rewrite it as the shortest canonical path.

Cut the path at every `/`. The pieces mean the following:

- a single dot `.` is the current directory and can be dropped;
- two dots `..` go up to the parent directory, and at the root they stay at the root;
- several `/` in a row count as one `/`;
- anything else is an ordinary file or directory name, including names made only of dots such as `...` and `....`.

The canonical path starts with `/`, has exactly one `/` between two neighbouring names, does not end with `/` (when the result is the root, print a single `/`), and contains neither `.` for the current directory nor `..` for the parent.

## Input
One line with a string path of length between 1 and 3000, without spaces.
path consists only of English letters, digits, `.`, `/` and `_`, and it starts with `/`.

## Output
One line: the canonical path.

## Sample explanation
Sample 1: `/home/` loses its trailing slash and becomes `/home`.
Sample 2: the two slashes in a row in `/home//foo/` count as one, giving `/home/foo`.
Sample 3: `..` leaves `Documents`, then `Pictures` is entered, giving `/home/user/Pictures`.
Sample 4: the root has no parent, so `/../` is still `/`.
Sample 5: `...` is an ordinary directory name and stays; `a` and `c` are each cancelled by the `..` after them and the final `.` is dropped, giving `/.../b/d`.

## Hints
- Split the path at `/` and skip the empty pieces and `.`.
- Keep the names of the directories you are currently inside on a stack: pop the top for `..`, push for an ordinary name.
- When the stack is empty, `..` does nothing; do not pop an empty stack.
- Only pieces exactly equal to `.` or `..` are special; `...`, `..a` and `a.` are ordinary names.
- Finally join the names on the stack with `/` and put a `/` in front; with an empty stack the answer is just `/`, not an empty line.
