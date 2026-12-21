import assert from 'node:assert/strict';
import { test } from 'node:test';
import {
  draftStorageKey,
  importSduojDraft,
  readCloudDraft,
  readEditorDraft,
  readEditorSettings,
  settingsKey,
} from '../lib/editor-settings';

const entries = new Map<string, string>();
Object.defineProperty(globalThis, 'localStorage', {
  configurable: true,
  value: {
    getItem: (key: string) => entries.get(key) ?? null,
    setItem: (key: string, value: string) => entries.set(key, value),
  },
});

test('山大版竖排仅作为默认布局，尊重已保存的布局', () => {
  assert.equal(readEditorSettings('u').layout, 'horizontal');
  assert.equal(readEditorSettings('u', 'vertical').layout, 'vertical');
  entries.set(settingsKey('u'), '{"layout":"horizontal"}');
  assert.equal(readEditorSettings('u', 'vertical').layout, 'horizontal');
  entries.set(settingsKey('u'), '{"layout":"vertical"}');
  assert.equal(readEditorSettings('u').layout, 'vertical');
});

test('按账号、语言与模式一次性迁移，不改写访客、旧版和原站草稿', () => {
  const oldKey = 'cswork:sduoj:guest:lc-1:acm:cpp';
  entries.set(oldKey, 'int main(){}');
  assert.equal(importSduojDraft('u', 'lc-1', 'cpp', 'acm'), null);
  assert.equal(importSduojDraft('guest', 'lc-1', 'cpp', 'leetcode'), null);
  assert.equal(importSduojDraft('guest', 'lc-1', 'go', 'acm'), null);
  assert.equal(importSduojDraft('guest', 'lc-1', 'cpp', 'acm'), 'int main(){}');
  assert.equal(importSduojDraft('guest', 'lc-1', 'cpp', 'acm'), null);
  assert.equal(entries.get(oldKey), 'int main(){}');
  assert.deepEqual(readEditorDraft('guest', 'lc-1', 'cpp', 'acm'), { code: 'int main(){}', updatedAt: 0 });
  entries.set('cswork:sduoj:u:sql-01:acm:sql', 'SELECT 1');
  entries.set('sde:u:sql-01:sql', 'SELECT 2');
  assert.equal(importSduojDraft('u', 'sql-01', 'sql', 'acm'), null);
  entries.set('cswork:sduoj:u:lc-2:leetcode:python', 'old');
  const local = draftStorageKey('u', 'lc-2', 'python', 'leetcode');
  entries.set(local, '{"code":"","updatedAt":1}');
  assert.equal(importSduojDraft('u', 'lc-2', 'python', 'leetcode'), null);
  assert.equal(entries.get(local), '{"code":"","updatedAt":1}');
});

test('仅在确认没有云草稿时允许迁移，读取失败或已取消不触发', async () => {
  const original = globalThis.fetch;
  let calls = 0;
  const check = (signal?: AbortSignal) => readCloudDraft(
    { problemId: 'lc-1', language: 'go', codingMode: 'leetcode' }, signal, () => { calls++ },
  );
  try {
    globalThis.fetch = async () => Response.json({draft: {code:'cloud',updatedAt:123}});
    assert.equal((await check())?.code, 'cloud');
    globalThis.fetch = async () => Response.json({draft:null}, {status:503});
    await check();
    globalThis.fetch = async () => Response.json({});
    await check();
    globalThis.fetch = async () => Response.json({draft:null});
    await check(AbortSignal.abort());
    assert.equal(calls, 0);
    await check();
    assert.equal(calls, 1);
  } finally {
    globalThis.fetch = original;
  }
});
