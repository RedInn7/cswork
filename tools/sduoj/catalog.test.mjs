import test from 'node:test';
import assert from 'node:assert/strict';
import { buildCatalog, groupNames } from './src/catalog.js';
import bank from './src/bank.json' with { type: 'json' };
import classic from '../../lib/content/classic-lists.json' with { type: 'json' };

test('仅显示当前接口可见的题目，保留真实题号和公司标签', () => {
  const [lc, oa] = buildCatalog([
    { id: 'lc-1', title: '两数之和', tags: ['灵神题单'], difficulty: '简单' },
    { id: 'oa-amazon-2', title: '技能水平分班', tags: ['OA', 'Amazon'], difficulty: '中等' },
  ]);
  assert.equal(lc.key, 'lc-1');
  assert.equal(lc.id, 1);
  assert.equal(lc.difficulty, 'Easy');
  assert.ok(lc.groups.includes('line500') && lc.groups.includes('leetcode-hot-100'));
  assert.ok(lc.samples.length && lc.reason && lc.tags.includes('灵神题单'));
  assert.deepEqual(oa.tags, ['OA', 'Amazon']);
  assert.equal(oa.id, oa.key);
  assert.equal(oa.difficulty, 'Medium');
  assert.deepEqual(oa.groups, ['oa']);
  assert.deepEqual(buildCatalog([]), []);
});

test('灵神题单全部补充，七组经典题单包含算法映射和书籍专属题号', () => {
  const line = buildCatalog(bank.map(({id}) => ({ id:'lc-' + id })));
  assert.equal(line.filter(p => p.groups.includes('line500')).length, 500);
  assert.equal(classic.length, 7);
  for (const list of classic) {
    assert.equal(groupNames[list.slug], list.nameZh);
    for (const section of list.groups) {
      const ids = section.refs
        ? section.refs.map(ref => ref.judge || (ref.lc && 'lc-' + ref.lc)).filter(Boolean)
        : section.numbers.map(n => 'lc-' + n);
      for (const p of buildCatalog(ids.map(id => ({ id })))) {
        assert.ok(p.groups.includes(list.slug), p.key);
        assert.equal(new Set(p.groups).size, p.groups.length);
      }
    }
  }
});

import {questionLink} from './src/links.js';
test('可评测题保留筛选和题号，只读题不进入评测',()=>{
  const from='#/problem?group=oa&q=hello%20world&p=3';
  const target=new URL(questionLink({key:'oa-example-1'},from),'https://cswork.org');
  assert.equal(target.pathname,'/sduoj/work');
  assert.equal(target.searchParams.get('from'),from);
  assert.equal(target.searchParams.get('problem'),'oa-example-1');
  assert.equal(questionLink({key:'oa-example-2',judgeAvailable:false},from),'#/problem/oa-example-2?group=oa&q=hello%20world&p=3');
});
