import assert from 'node:assert/strict';
import { test } from 'node:test';
import { register } from 'node:module';
import { JSDOM } from 'jsdom';
import { createElement, act } from 'react';

// CSS imports load as empty modules.
register(
  `data:text/javascript,${encodeURIComponent(`export async function load(u,c,n){if(u.endsWith('.css'))return {format:'module',source:'export default {}',shortCircuit:true};return n(u,c);}`)}`,
  import.meta.url,
);
const dom = new JSDOM('<!doctype html><div id="root"></div>', { url: 'https://cswork.test/?view=problems&library=by' });
for (const name of ['window', 'document', 'HTMLElement', 'Element', 'Node', 'Event', 'MouseEvent', 'localStorage', 'sessionStorage', 'navigator'])
  Object.defineProperty(globalThis, name, { configurable: true, value: dom.window[name] });
window.matchMedia = () => ({ matches: false, addEventListener() {}, removeEventListener() {} });
globalThis.IS_REACT_ACT_ENVIRONMENT = true;
const { createRoot } = await import('react-dom/client');

// The bank's 保研机试 section (?view=problems&library=by): the SQL track's grouped list over lib/content/baoyan.json.
test('保研机试 lists published problems by school, each row tagged with its exam', async () => {
  const { AlgorithmLibrary } = await import('../components/algorithm-library.tsx');
  const track = (await import('../lib/content/baoyan.json', { with: { type: 'json' } })).default;
  const ids = track.groups.flatMap((group) => group.ids);
  const navigations = [];
  const root = createRoot(document.getElementById('root'));
  try {
    await act(async () =>
      root.render(
        createElement(AlgorithmLibrary, {
          navigate: (...args) => navigations.push(args),
          availableProblemIds: [...ids, 'core-deque'],
          collection: 'by',
          activity: [{ problem_id: ids[0], created_at: 1 }],
          signedIn: true,
        }),
      ),
    );
    assert.match(document.querySelector('.algorithm-library-tracks [aria-pressed="true"]').textContent, /保研机试|Grad Exam \(CN\)/);
    assert.deepEqual(
      [...document.querySelectorAll('.classic-group h2')].map((h) => h.id),
      track.groups.map((group) => `by-group-${group.key}`),
    );
    const rows = [...document.querySelectorAll('a.study-row')];
    assert.equal(rows.length, ids.length);
    for (const [k, row] of rows.entries()) {
      const item = track.problems.find((p) => p.id === ids[k]);
      assert.ok([item.tagZh, item.tagEn].includes(row.querySelector('.classic-twin').textContent), ids[k]);
    }
    assert.ok(document.querySelector('a.study-row[data-next]').getAttribute('href').endsWith(ids[1]));
    await act(async () => rows[2].dispatchEvent(new MouseEvent('click', { bubbles: true, cancelable: true })));
    assert.deepEqual(navigations.at(-1), ['problem', { problem: ids[2] }]);
    assert.equal(sessionStorage.getItem('cswork:problem-library'), 'by');
  } finally {
    await act(async () => root.unmount());
  }
});
