import type { OaFunction } from '../oa-function';
import type { CodeLanguage } from '../problems';
import { oaArgumentParser } from './oa-function-parser';

const scalars: Record<string, Record<CodeLanguage, string>> = {
  integer: { python: 'int', cpp: 'int', java: 'int', go: 'int' },
  long: { python: 'int', cpp: 'long long', java: 'long', go: 'int64' },
  string: { python: 'str', cpp: 'string', java: 'String', go: 'string' },
};

function typeName(type: string, language: CodeLanguage): string {
  if (!type.endsWith('[]')) return scalars[type][language];
  const item = typeName(type.slice(0, -2), language);
  switch (language) {
    case 'python':
      return `List[${item}]`;
    case 'cpp':
      return `vector<${item}>`;
    case 'go':
      return `[]${item}`;
    case 'java':
      return `${item}[]`;
  }
}

function template(fn: OaFunction, language: CodeLanguage) {
  const args = fn.params.map(({ name, type }) => {
    const value = typeName(type, language);
    if (language === 'python') return `${name}: ${value}`;
    if (language === 'go') return `${name} ${value}`;
    if (language === 'cpp' && type.endsWith('[]')) return `${value}& ${name}`;
    return `${value} ${name}`;
  });
  const result = typeName(fn.result, language);
  const call = `${fn.name}(${args.join(', ')})`;
  switch (language) {
    case 'python':
      return `class Solution:\n    def ${fn.name}(${['self', ...args].join(', ')}) -> ${result}:\n        pass`;
    case 'cpp':
      return `class Solution {\npublic:\n    ${result} ${call} {\n        \n    }\n};`;
    case 'java':
      return `class Solution {\n    public ${result} ${call} {\n        \n    }\n}`;
    case 'go':
      return `func ${call} ${result} {\n    \n}`;
  }
}

// LeetCode's string codec only accepts a single line. OA judges also accept
// multiline answers. Keep the same size and UTF-8 checks in both drivers.
const invalidText = '请返回有效的字符串';
const oaStringWriter = String.raw`from result_contract import valid_text as _cswork_valid_text
def _cswork_write_text(spec, result):
    if not _cswork_valid_text(result):
        raise ValueError(${JSON.stringify(invalidText)})
    _cswork_sys.stdout.write(result)
    # Strict checkers distinguish no output ("") from one blank line ("\n").
    if result and not result.endswith('\n'):
        _cswork_sys.stdout.write('\n')
_cswork_runtime.write_result = _cswork_write_text
`;

/** Only the templates are public. The judge parses the original package's
 * stdin for submissions and uses the standard JSON argument path for runs. */
export function buildOaContract(fn: OaFunction, pythonPrefix: string) {
  // Zero keeps these signatures out of LeetCode's problem-specific codecs.
  const spec = {
    number: 0,
    method: fn.name,
    parse: oaArgumentParser(fn),
    resultKind: fn.result === 'string' ? 'string' : 'integer',
  };
  const setup =
    `_cswork_oa_spec = ${JSON.stringify(spec)}\n` +
    (spec.resultKind === 'string' ? oaStringWriter : '');
  const python = template(fn, 'python');
  return {
    number: spec.number,
    spec,
    signature: { params: fn.params, return: { type: fn.result } },
    templates: {
      python,
      cpp: template(fn, 'cpp'),
      java: template(fn, 'java'),
      go: template(fn, 'go'),
    },
    pythonTemplate: python,
    pythonWrapper: `${pythonPrefix}${setup}_cswork_runtime.install(_cswork_oa_spec, globals())
__CSWORK_USER_SOURCE__

if __name__ == "__main__":
    _cswork_runtime.python_main(_cswork_oa_spec, globals())
`,
    nativeBridge: `${setup}if __name__ == "__main__":
    _cswork_runtime.native_main(_cswork_oa_spec, __CSWORK_NATIVE_COMMAND__)
`,
  };
}
