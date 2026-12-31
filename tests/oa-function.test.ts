import assert from 'node:assert/strict';
import test from 'node:test';
import {
  oaFunction,
  oaStdin,
  oaArguments,
  type OaFunction,
} from '../lib/oa-function';
import { leetcodePublicSample } from '../lib/leetcode-public-samples';

function shape(layout: string, ...types: string[]): OaFunction {
  return {
    name: 'solve',
    layout,
    params: types.map((type, i) => ({ name: 'p' + i, type })),
    result: 'string',
  };
}
function roundTrip(spec: OaFunction, input: string, args: unknown[]) {
  assert.deepEqual(oaArguments(spec, input), args);
  assert.equal(
    oaStdin(spec, args.map((x) => JSON.stringify(x)).join('\n')),
    input,
  );
}
void test('OA 样例使用原函数参数，隐藏数组长度并保留返回值前导零', () => {
  const sample = leetcodePublicSample('oa-amazon-2', {
    input: '4 3\n4 8 1 7\n',
    expectedOutput: '2\n',
  });
  assert.equal(sample?.input, 'levels = [4,8,1,7]\nmaxSpread = 3');
  assert.equal(
    leetcodePublicSample('oa-amazon-10', {
      input: '4\n4 5 6 7\n',
      expectedOutput: '04\n',
    })?.output,
    '04',
  );
  assert.equal(oaFunction('oa-fake-99999'), null);
});
void test('多行、按列分组、不等长数组、矩阵和文本都能还原参考解输入', () => {
  roundTrip(shape('*0', 'string[]'), '  x \n\n y  \n', [['  x ', '', ' y  ']]);
  roundTrip(shape('*0', 'string[]'), '', [[]]);
  roundTrip(shape('#0/*0,1', 'integer[]', 'integer[]'), '2\n1 2\n3 4\n', [
    [1, 3],
    [2, 4],
  ]);
  roundTrip(
    shape('#1 #0/1/0', 'integer[]', 'long[]'),
    '2 1\n6000000000 8\n7\n',
    [[7], [6000000000, 8]],
  );
  roundTrip(shape('#0 ^0/*0', 'integer[][]'), '2 2\n1 2\n3 4\n', [
    [
      [1, 2],
      [3, 4],
    ],
  ]);
  roundTrip(shape('#0 ^0/*0', 'string[]'), '2 3\n001\n110\n', [['001', '110']]);
});
void test('拒绝类型错误、位宽丢失、错列和不符合声明宽度的自定义输入', () => {
  for (const x of [
    '[1.0]',
    '[1e2]',
    '[2147483648]',
    '[true]',
    '[null]',
    '[1]\n2',
    'invalid',
  ])
    assert.equal(oaStdin(shape('#0/0', 'integer[]'), x), null);
  assert.equal(oaStdin(shape('0', 'long'), '9007199254740993'), null);
  assert.equal(
    oaStdin(shape('#0/*0,1', 'integer[]', 'integer[]'), '[1,2]\n[3]'),
    null,
  );
  assert.equal(oaStdin(shape('#0 ^0/*0', 'integer[][]'), '[[1,2],[3]]'), null);
  assert.equal(oaStdin(shape('0', 'string[]'), '["a b"]'), null);
  assert.equal(oaStdin(shape('*0', 'string[]'), '["a\\nb"]'), null);
});
