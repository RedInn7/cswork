import { oaRows, type OaFunction } from '../oa-function';

/** Build the judge's parse step from the same row layout used by examples.
 * Only registry indices/types select instructions. Never splice an input into Python source. */
export function oaArgumentParser(spec: OaFunction) {
  const code = [
    'text=sys.stdin.read()',
    "lines=text.removesuffix('\\n').split('\\n') if text else []",
    `args=[None]*${spec.params.length}`,
  ];
  for (const [r, row] of oaRows(spec).entries()) {
    const first = row[0];
    if (first.startsWith('*')) {
      const ids = first.slice(1).split(',').map(Number);
      if (ids.length === 1) {
        const rest = `lines[${r}:]`;
        const matrix = `[list(map(int,line.split())) for line in ${rest}]`;
        code.push(
          `args[${ids[0]}]=${spec.params[ids[0]].type === 'string[]' ? rest : matrix}`,
        );
      } else {
        code.push(`rows=[line.split() for line in lines[${r}:]]`);
        ids.forEach((i, col) =>
          code.push(`args[${i}]=[int(row[${col}]) for row in rows]`),
        );
      }
      continue;
    }
    row.forEach((key, col) => {
      if (key.startsWith('#') || key.startsWith('^')) return;
      const i = Number(key);
      const type = spec.params[i].type;
      const line =
        row.length === 1 ? `lines[${r}]` : `lines[${r}].split()[${col}]`;
      const text = type.endsWith('[]') ? `${line}.split()` : line;
      const numeric = type.endsWith('[]')
        ? `list(map(int,${text}))`
        : `int(${text})`;
      code.push(`args[${i}]=${type.startsWith('string') ? text : numeric}`);
    });
  }
  return code.join('\n');
}
