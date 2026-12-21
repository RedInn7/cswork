import assert from 'node:assert/strict';
import test from 'node:test';
const historyModule = await import('../tools/sduoj/src/history.js');
const { loadHistory } = historyModule.default ?? historyModule;

for (const user of [null, { id: 'student' }]) {
  test(user ? '山大版使用跨轮次正式通过记录' : '山大版游客可读目录且不请求私有记录', async (t) => {
    const records = user ? [{ problem_id: 'lc-1', status: 'wrong_answer' }] : [];
    const responses = {
      '/api/bootstrap': {
        person: user, submissions: records, activity: [],
        problems: [{ id: 'lc-1' }, { id: 'oa-a-1', title: '已发布', difficulty: '中等' }],
        daily: user ? { id: 'oa-a-1' } : null,
      },
      '/api/oj/oa-library?catalog=1': { items: [
        { id: 'oa-a-1', judgeStatus: 'ready', companyName: 'A', difficulty: '简单' },
        { id: 'oa-a-2', judgeStatus: 'reading_only' },
        { id: 'oa-a-3', judgeStatus: 'ready' },
      ] },
      '/api/oj/history': { items: [
        { problemId: 'lc-1', firstAcAt: 1234, lastStatus: 'wrong_answer' },
        { problemId: 'oa-a-1', firstAcAt: null },
      ] },
    };
    const fetch = t.mock.method(globalThis, 'fetch', async (url) => Response.json(responses[url]));
    const result = await loadHistory();
    assert.equal(fetch.mock.callCount(), user ? 3 : 2);
    assert.deepEqual(result.records, records);
    assert.deepEqual(result.solved, user ? ['lc-1'] : []);
    assert.equal(result.daily, user ? 'oa-a-1' : null);
    assert.deepEqual(result.problems.map((p) => p.id), ['lc-1', 'oa-a-1', 'oa-a-2']);
    assert.equal(result.problems[1].difficulty, '简单');
    assert.equal(result.problems[1].title, '已发布');
    assert.equal(result.problems[1].companyName, 'A');
    assert.equal(result.problems[2].judgeAvailable, false);
  });
}
