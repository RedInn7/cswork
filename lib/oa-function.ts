import functions from './content/oa-functions.json';

export type OaFunction = {
  name: string;
  params: { name: string; type: string }[];
  result: string;
  layout: string;
};

// One entry per verified judge package. The browser sees signatures only, never
// solutions, case data or code to execute. No adapter for statement-only IDs.
export function oaFunction(id: string): OaFunction | null {
  return id.startsWith('oa-')
    ? ((functions as Record<string, OaFunction>)[id] ?? null)
    : null;
}

// Each slash starts a new line. A number is a parameter index, #i a length,
// ^i a width, *i the remaining rows, *i,j the columns of those rows.
// Example: "#0 1/0" represents n, k on the first line, then the n values.
export function oaRows(spec: OaFunction) {
  return spec.layout.split('/').map((row) => row.split(' '));
}

function lines(text: string) {
  return text === ''
    ? []
    : text.replace(/\r\n/g, '\n').replace(/\n$/, '').split('\n');
}

function fields(text: string) {
  return text.trim() ? text.trim().split(/\s+/) : [];
}

/** Public example -> one JSON value per argument. Keep blank lines and whitespace in strings. */
export function oaArguments(spec: OaFunction, input: string): unknown[] {
  const raw = lines(input);
  const args: unknown[] = [];
  const value = (text: string, i: number) =>
    spec.params[i].type.startsWith('string') ? text : Number(text);
  for (const [r, row] of oaRows(spec).entries()) {
    const first = row[0];
    if (first.startsWith('*')) {
      const ids = first.slice(1).split(',').map(Number);
      const rest = raw.slice(r);
      if (ids.length === 1 && spec.params[ids[0]].type === 'string[]')
        args[ids[0]] = rest;
      else {
        const matrix = rest.map((line) => fields(line).map(Number));
        if (ids.length === 1) args[ids[0]] = matrix;
        else
          ids.forEach((i, col) => {
            args[i] = matrix.map((values) => values[col]);
          });
      }
    } else if (
      row.length === 1 &&
      spec.params[Number(first)]?.type.endsWith('[]')
    ) {
      const i = Number(first);
      args[i] = fields(raw[r]).map((text) => value(text, i));
    } else {
      const parts = row.length === 1 ? [raw[r]] : fields(raw[r]);
      row.forEach((key, col) => {
        if (!key.startsWith('#') && !key.startsWith('^'))
          args[Number(key)] = value(parts[col], Number(key));
      });
    }
  }
  return args;
}

function valid(value: unknown, type: string): boolean {
  if (type.endsWith('[]')) {
    const inner = type.slice(0, -2);
    return Array.isArray(value) && value.every((item) => valid(item, inner));
  }
  if (type === 'string')
    return (
      typeof value === 'string' &&
      !/[\r\n]/.test(value) &&
      !value.includes('\0')
    );
  return (
    typeof value === 'number' &&
    Number.isSafeInteger(value) &&
    (type === 'long' || (value >= -2147483648 && value <= 2147483647))
  );
}

/** Inverse for the existing stdin reference program. Never reinterpret user strings as code. */
export function oaStdin(spec: OaFunction, input: string): string | null {
  const values = lines(input);
  // Python decodes 1.0 and 1e0 as floats, even though JS treats both as integers.
  if (
    values.length !== spec.params.length ||
    values.some(
      (text, i) =>
        !spec.params[i].type.startsWith('string') && /\d[.eE]/.test(text),
    )
  )
    return null;
  let args: unknown[];
  try {
    args = values.map((line) => JSON.parse(line));
  } catch {
    return null;
  }
  if (!spec.params.every((p, i) => valid(args[i], p.type))) return null;
  const output: string[] = [];
  for (const row of oaRows(spec)) {
    for (const key of row) {
      if (!key.startsWith('^')) continue;
      const matrix = args[Number(key.slice(1))] as (unknown[] | string)[];
      if (matrix.some((item) => item.length !== matrix[0].length)) return null;
    }
    if (row[0].startsWith('*')) {
      const columns = row[0]
        .slice(1)
        .split(',')
        .map((i) => args[Number(i)] as unknown[]);
      if (columns.some((column) => column.length !== columns[0].length))
        return null;
      if (columns.length === 1) {
        for (const value of columns[0])
          output.push(Array.isArray(value) ? value.join(' ') : String(value));
      } else {
        for (let j = 0; j < columns[0].length; j++)
          output.push(columns.map((c) => c[j]).join(' '));
      }
    } else {
      output.push(
        row
          .map((key) => {
            if (key.startsWith('#'))
              return (args[Number(key.slice(1))] as unknown[]).length;
            if (key.startsWith('^'))
              return (
                (args[Number(key.slice(1))] as unknown[][])[0]?.length ?? 0
              );
            const arg = args[Number(key)];
            return Array.isArray(arg) ? arg.join(' ') : arg;
          })
          .join(' '),
      );
    }
  }
  const raw = output.length ? output.join('\n') + '\n' : '';
  // For example a token array containing a space cannot round-trip to stdin.
  return JSON.stringify(oaArguments(spec, raw)) === JSON.stringify(args)
    ? raw
    : null;
}
