import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import test from 'node:test';
import {
  LEETCODE_HARNESS_VERSION,
  LEETCODE_SUPPORT,
  leetcodeContract,
  leetcodeHarnessVersion,
  leetcodeParams,
  leetcodeReturnType,
  leetcodeSource,
  leetcodeTemplates,
} from '../lib/server/leetcode-mode';
import { buildOaContract } from '../lib/server/oa-function-mode';

const id = 'oa-amazon-2';
const memoryKiB = 262144;

function python(source: string, input: string, custom = false) {
  const run = spawnSync(
    'python3',
    ['-I', '-c', source, ...(custom ? ['--leetcode-input'] : [])],
    { input, encoding: 'utf8', timeout: 10000 },
  );
  if (run.error) throw run.error;
  assert.equal(run.status, 0, run.stderr);
  return run.stdout;
}

void test('Amazon OA 四种语言的函数签名一致，模板不暴露判题驱动', () => {
  const templates = leetcodeTemplates(id)!;
  assert.match(
    templates.python,
    /class Solution:\s+def groupStudents\(self, levels: List\[int\], maxSpread: int\) -> int:/,
  );
  assert.match(
    templates.cpp,
    /class Solution \{\s+public:\s+int groupStudents\(vector<int>& levels, int maxSpread\)/,
  );
  assert.match(
    templates.java,
    /class Solution \{\s+public int groupStudents\(int\[\] levels, int maxSpread\)/,
  );
  assert.match(
    templates.go,
    /^func groupStudents\(levels \[\]int, maxSpread int\) int/,
  );
  for (const template of Object.values(templates))
    assert.doesNotMatch(template, /__CSWORK_|_cswork_runtime|sys\.stdin/);
  assert.deepEqual(leetcodeParams(id), [
    { name: 'levels', type: 'integer[]' },
    { name: 'maxSpread', type: 'integer' },
  ]);
  assert.equal(leetcodeReturnType(id), 'integer');
  assert.equal(leetcodeContract(id)!.number, 0);
});

void test('OA 二维长整数参数与长整数返回值保留各语言的位宽', () => {
  const { templates, spec } = buildOaContract(
    {
      name: 'rowSum',
      params: [{ name: 'grid', type: 'long[][]' }],
      result: 'long',
      layout: '#0 ^0/*0',
    },
    'from typing import *\n',
  );
  assert.ok(
    templates.python.includes('grid: List[List[int]]') &&
      templates.python.includes('-> int'),
  );
  assert.ok(
    templates.cpp.includes('long long rowSum(vector<vector<long long>>& grid)'),
  );
  assert.ok(templates.java.includes('long rowSum(long[][] grid)'));
  assert.ok(templates.go.includes('func rowSum(grid [][]int64) int64'));
  assert.equal(spec.resultKind, 'integer');
});

void test('OA 适配器按题目独立绑定版本，原 LeetCode 版本不变', () => {
  const version = leetcodeHarnessVersion(id);
  assert.match(version, /^[a-f0-9]{64}$/);
  assert.equal(leetcodeHarnessVersion(id), version);
  assert.notEqual(leetcodeHarnessVersion('oa-amazon-1'), version);
  assert.notEqual(version, LEETCODE_HARNESS_VERSION);
  assert.equal(leetcodeHarnessVersion('lc-1'), LEETCODE_HARNESS_VERSION);
});

void test('没有已核验适配器的 OA 题不生成模板，也不能构造运行程序', () => {
  const missing = 'oa-no-such-judge-contract';
  assert.equal(leetcodeContract(missing), null);
  assert.equal(leetcodeTemplates(missing), null);
  assert.equal(leetcodeParams(missing), null);
  assert.throws(
    () => leetcodeSource(missing, 'python', '', memoryKiB),
    /adapter unavailable/,
  );
});

void test('OA 编译语言走标准函数调用和原生驱动，无需本地编译器', () => {
  const templates = leetcodeTemplates(id)!;
  for (const language of ['cpp', 'java', 'go'] as const) {
    const { source, bridgeSource } = leetcodeSource(
      id,
      language,
      templates[language],
      memoryKiB,
    );
    assert.ok(bridgeSource);
    assert.ok(bridgeSource.startsWith(LEETCODE_SUPPORT));
    assert.doesNotMatch(bridgeSource, /__CSWORK_NATIVE_COMMAND__/);
    assert.match(bridgeSource, /_cswork_runtime\.native_main\(/);
    if (language === 'java') {
      assert.match(source, /CsworkRuntime\.main\(/);
      assert.ok(bridgeSource.includes('/usr/bin/java'));
    } else {
      assert.match(
        source,
        language === 'cpp'
          ? /&Solution::groupStudents/
          : /cscall\(groupStudents,/,
      );
      assert.ok(bridgeSource.includes('./main'));
    }
  }
});

void test('OA 正式评测读取原始输入，自定义运行按参数逐行读取 JSON', () => {
  const code = leetcodeTemplates(id)!.python.replace(
    'pass',
    [
      'count, end = 0, -1',
      'for level in sorted(levels):',
      '    if level > end:',
      '        count += 1',
      '        end = level + maxSpread',
      'return count',
    ].join('\n        '),
  );
  const { source } = leetcodeSource(id, 'python', code, memoryKiB);
  assert.equal(python(source, '4 3\n4 8 1 7\n'), '2\n');
  assert.equal(python(source, '[4,8,1,7]\n3\n', true), '2\n');
});

void test('OA 严格文本判题区分空输出、空行和多行中文，完整保留首尾空格', () => {
  const contract = buildOaContract(
    {
      name: 'renderRows',
      params: [{ name: 'rows', type: 'string[]' }],
      result: 'string',
      layout: '#0/*0',
    },
    'from typing import *\n',
  );
  const solution = contract.pythonTemplate.replace(
    'pass',
    'return "\\n".join(rows)',
  );
  const source =
    LEETCODE_SUPPORT +
    contract.pythonWrapper.replace('__CSWORK_USER_SOURCE__', solution);
  assert.equal(python(source, '0\n'), '');
  assert.equal(python(source, '2\n\n\n'), '\n');
  assert.equal(
    python(source, '3\n  第一行  \n\n末行 \n'),
    '  第一行  \n\n末行 \n',
  );
  assert.equal(
    python(source, '["尾部空行  ","",""]\n', true),
    '尾部空行  \n\n',
  );
});
