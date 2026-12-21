import test from 'node:test';
import assert from 'node:assert/strict';
import { buildCatalog, groupNames } from './src/catalog.js';
import bank from './src/bank.json' with { type: 'json' };
import classic from '../../lib/content/classic-lists.json' with { type: 'json' };

test('仅显示当前接口可见的题目，保留真实题号和公司标签', () => {
  const [lc, oa] = buildCatalog([
    { id: 'lc-1', title: '两数之和', tags: ['灵神题单'], difficulty: '简单' },
    {
      id: 'oa-amazon-2',
      title: '技能水平分班',
      tags: ['OA', 'Amazon'],
      difficulty: '中等',
    },
  ]);
  assert.equal(lc.key, 'lc-1');
  assert.equal(lc.id, 1);
  assert.equal(lc.difficulty, 'Easy');
  assert.ok(
    lc.groups.includes('line500') && lc.groups.includes('leetcode-hot-100'),
  );
  assert.ok(lc.samples.length && lc.reason && lc.tags.includes('灵神题单'));
  assert.deepEqual(oa.tags, ['OA', 'Amazon']);
  assert.equal(oa.id, oa.key);
  assert.equal(oa.difficulty, 'Medium');
  assert.deepEqual(oa.groups, ['oa']);
  assert.deepEqual(buildCatalog([]), []);
});

test('灵神题单全部补充，七组经典题单包含算法映射和书籍专属题号', () => {
  const line = buildCatalog(bank.map(({ id }) => ({ id: 'lc-' + id })));
  assert.equal(line.filter((p) => p.groups.includes('line500')).length, 500);
  assert.equal(classic.length, 7);
  for (const list of classic) {
    assert.equal(groupNames[list.slug], list.nameZh);
    for (const section of list.groups) {
      const ids = section.refs
        ? section.refs
            .map((ref) => ref.judge || (ref.lc && 'lc-' + ref.lc))
            .filter(Boolean)
        : section.numbers.map((n) => 'lc-' + n);
      for (const p of buildCatalog(ids.map((id) => ({ id })))) {
        assert.ok(p.groups.includes(list.slug), p.key);
        assert.equal(new Set(p.groups).size, p.groups.length);
      }
    }
  }
});

import { questionLink } from './src/links.js';
test('可评测题保留筛选和题号，只读题不进入评测', () => {
  const from = '#/problem?group=oa&q=hello%20world&p=3';
  const target = new URL(
    questionLink({ key: 'oa-example-1' }, from),
    'https://cswork.org',
  );
  assert.equal(target.pathname, '/sduoj/work');
  assert.equal(target.searchParams.get('from'), from);
  assert.equal(target.searchParams.get('problem'), 'oa-example-1');
  assert.equal(
    questionLink({ key: 'oa-example-2', judgeAvailable: false }, from),
    '#/problem/oa-example-2?group=oa&q=hello%20world&p=3',
  );
});

import { trackRows, shelves, trackHref } from './src/tracks.js';
import ling from '../../lib/content/ling-curated-500.json' with { type: 'json' };

test('首页可直接进入所有题单与专项，灵神按原章节顺序练习', () => {
  const links = shelves.flatMap(([, items]) => items.map(([id]) => id));
  for (const id of Object.keys(groupNames)) assert.ok(links.includes(id), id);
  assert.equal(trackHref('mock'), '/sduoj/work?view=mock');
  const rows = trackRows(
    buildCatalog(bank.map((x) => ({ id: 'lc-' + x.id }))),
    'line500',
  );
  assert.deepEqual(
    rows.map((p) => p.id),
    ling.map((x) => x.number),
  );
  assert.equal(new Set(rows.map((p) => p.chapter)).size, 35);
  assert.deepEqual(trackRows([], 'line500'), []);
});
test('经典题单保留章节、书号、原题和站外条目，不能把取模版标记为已通过', () => {
  for (const list of classic) {
    const rows = trackRows(
      buildCatalog([{ id: 'lc-343' }, { id: 'lc-1' }]),
      list.slug,
    );
    assert.deepEqual(
      rows.map((r) => r.chapter),
      list.groups.flatMap((g) => (g.refs || g.numbers).map(() => g.nameZh)),
    );
    assert.ok(
      rows
        .filter((r) => r.external)
        .every(
          (r) =>
            r.judgeAvailable === false &&
            r.external.startsWith('https://leetcode.cn/'),
        ),
    );
    if (list.slug === 'sword-offer') {
      assert.equal(rows.find((r) => r.ref === '14-I').key, 'lc-343');
      assert.match(
        rows.find((r) => r.ref === '14-II').external,
        /jian-sheng-zi-ii-lcof/,
      );
    }
  }
});

import { uniqueExercises } from './src/tracks.js';
test('Blind 75 的第 23 题在链表和堆均可练习，总进度只计一次', () => {
  const rows = trackRows(buildCatalog([{ id: 'lc-23' }]), 'blind-75');
  assert.deepEqual(
    rows.filter((p) => p.key === 'lc-23').map((p) => p.chapter),
    ['链表', '堆'],
  );
  assert.equal(uniqueExercises(rows).length, 75);
  assert.equal(uniqueExercises(trackRows([], 'sword-offer')).length, 75);
});
