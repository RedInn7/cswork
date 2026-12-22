import { test } from 'node:test';
import assert from 'node:assert/strict';
import { oaQuiz, gradeQuiz } from '../lib/oa-quiz';

void test('单选自测支持错答反馈，不能把空选项或代码题当作通过', () => {
  const ids = [
    'oa-sig-7',
    ...Array.from({ length: 6 }, (_, i) => 'oa-meshy-' + (i + 1)),
    ...[1, 3, 5, 7, 8, 9, 10, 11, 12, 13, 14, 16, 17, 18, 19, 20].map(
      (i) => 'oa-paycom-' + i,
    ),
  ];
  for (const id of ids) {
    const q = oaQuiz(id)!;
    assert.ok(q && q.why.length > 0);
    assert.equal(gradeQuiz(id, -1), null);
    assert.equal(gradeQuiz(id, q.options.length), null);
    assert.equal(
      q.options.filter((_, i) => gradeQuiz(id, i)?.startsWith('回答正确'))
        .length,
      1,
    );
  }
  assert.equal(gradeQuiz('oa-paycom-2', 0), null);
  assert.match(gradeQuiz('oa-sig-7', 0)!, /52/);
  assert.match(gradeQuiz('oa-paycom-16', 2)!, /^回答正确/);
});
