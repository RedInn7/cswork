import assert from 'node:assert/strict';
import { test } from 'node:test';
import { readFileSync } from 'node:fs';
import { register } from 'node:module';
import { createElement } from 'react';
import { renderToStaticMarkup } from 'react-dom/server';

register(
  `data:text/javascript,${encodeURIComponent(`export async function load(u,c,n){if(u.endsWith('.css'))return {format:'module',source:'',shortCircuit:true};return n(u,c);}`)}`,
  import.meta.url,
);

const { FailureChecklist } = await import('../components/constraint-hints.tsx');

test('the checklist: lines and links when it has checks, nothing otherwise', () => {
  const html = (props) =>
    renderToStaticMarkup(
      createElement(FailureChecklist, { codingMode: 'leetcode', code: '', stderr: '', bounds: null, statement: '', english: false, ...props }),
    );
  assert.equal(html({ status: 'accepted', language: 'python' }), '');
  assert.equal(html({ status: 'wrong_answer', language: 'sql' }), '');
  const code = ['def bfs(root):', '    queue = [root]', '    while queue:', '        node = queue.pop(0)'].join('\n');
  const zh = html({ status: 'time_limit', language: 'python', code });
  assert.match(zh, /排查清单：先看这几处/);
  assert.match(zh, /第 4 行/);
  assert.match(zh, /href="\/topics\/binary-tree#topic-pitfalls">看专题</);
  assert.equal((zh.match(/<li/g) ?? []).length, 3);
  const en = html({ status: 'runtime_error', language: 'python', codingMode: 'acm', stderr: 'RecursionError', english: true });
  assert.match(en, /What to check first/);
  assert.match(en, /href="\/judge-environment#recursion">Judge environment</);
});

test('题面不再显示复杂度预算，排查清单只在普通练习中出现', () => {
  const source = readFileSync(new URL('../components/problem-workspace.tsx', import.meta.url), 'utf8');
  assert.doesNotMatch(source, /ComplexityBudget|complexity-budget|复杂度预算|复杂度预估|Complexity budget/);
  assert.match(source, /\{!examMode && !wb\.on && drillN === null && submission\.mode !== 'drill' && \(\s*<FailureChecklist/);
  // The generic "correct but too slow" line stays.
  assert.match(readFileSync(new URL('../components/oj-results.tsx', import.meta.url), 'utf8'), /正确但太慢/);
  const env = readFileSync(new URL('../app/judge-environment/page.tsx', import.meta.url), 'utf8');
  for (const id of ['limits', 'recursion', 'io']) assert.match(env, new RegExp(`<h2 id="${id}">`));
  assert.match(readFileSync(new URL('../app/topics/views.tsx', import.meta.url), 'utf8'), /id="topic-pitfalls"/);
});
