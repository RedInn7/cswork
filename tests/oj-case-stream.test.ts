import test from 'node:test';
import assert from 'node:assert/strict';
import {
  orderedCaseResults,
  shareRepeatedRuns,
  caseConcurrency,
  createSlots,
} from '../lib/server/oj-case-stream';
const turn = () => new Promise((resolve) => setImmediate(resolve));
test('early failure aborts active neighbour without launching later cases', async () => {
  const controller = new AbortController();
  const started: number[] = [];
  for await (const _ of orderedCaseResults(
    [0, 1, 2],
    async (n) => {
      started.push(n);
      if (n === 1)
        await new Promise<void>((resolve) => {
          controller.signal.addEventListener('abort', () => resolve(), {
            once: true,
          });
          setTimeout(resolve, 100);
        });
      return n;
    },
    2,
    () => controller.abort(),
  ))
    break;
  assert.equal(controller.signal.aborted, true);
  assert.deepEqual(started, [0, 1]);
});
test('two cases run concurrently, results remain in order, all cases execute', async () => {
  const release = new Map<number, (value: number) => void>();
  const started: number[] = [],
    seen: number[] = [];
  const work = (async () => {
    for await (const { item, result } of orderedCaseResults(
      [0, 1, 2, 3],
      (n) => {
        started.push(n);
        return new Promise<number>((resolve) => release.set(n, resolve));
      },
      2,
    )) {
      assert.equal(item, result);
      seen.push(result);
    }
  })();
  await turn();
  assert.deepEqual(started, [0, 1]);
  release.get(1)!(1);
  await turn();
  assert.deepEqual(seen, []);
  release.get(0)!(0);
  await turn();
  assert.deepEqual(seen, [0, 1]);
  assert.deepEqual(started, [0, 1, 2, 3]);
  release.get(3)!(3);
  release.get(2)!(2);
  await work;
  assert.deepEqual(seen, [0, 1, 2, 3]);
});
test('early stop drains only the active neighbour before releasing resources', async () => {
  let neighbourDone!: () => void,
    finished = false;
  const started: number[] = [];
  const work = (async () => {
    for await (const _ of orderedCaseResults(
      [0, 1, 2],
      async (n) => {
        started.push(n);
        if (n === 1)
          await new Promise<void>((resolve) => (neighbourDone = resolve));
        return n;
      },
      2,
    ))
      break;
    finished = true;
  })();
  await turn();
  assert.deepEqual(started, [0, 1]);
  assert.equal(finished, false);
  neighbourDone();
  await work;
  assert.equal(finished, true);
  assert.deepEqual(started, [0, 1]);
});
test('rejected later case is handled immediately and propagated in case order', async () => {
  const seen: number[] = [];
  await assert.rejects(async () => {
    for await (const { result } of orderedCaseResults(
      [0, 1],
      async (n) => {
        if (n === 1) throw new Error('engine failed');
        await turn();
        return n;
      },
      2,
    ))
      seen.push(result);
  }, /engine failed/);
  assert.deepEqual(seen, [0]);
});
test('large-memory problems stay serial and zero cases stay empty', async () => {
  assert.equal(caseConcurrency(256 * 1024), 4);
  assert.equal(caseConcurrency(512 * 1024), 4);
  assert.equal(caseConcurrency(256 * 1024, true), 2, 'exclusive keeps two');
  assert.equal(caseConcurrency(512 * 1024 + 1, true), 1);
  assert.equal(caseConcurrency(512 * 1024 + 1), 1);
  let active = 0;
  for await (const _ of orderedCaseResults(
    [1, 2],
    async (n) => {
      assert.equal(active++, 0);
      await turn();
      active--;
      return n;
    },
    1,
  )) {
  }
  for await (const _ of orderedCaseResults(
    [],
    async () => {
      throw new Error('unreachable');
    },
    2,
  ))
    assert.fail();
});

test('case slots cap sandboxes across submissions in FIFO order', async () => {
  const { acquire, contended } = createSlots(2);
  const signal = new AbortController().signal;
  const a = await acquire(signal);
  const b = await acquire(signal);
  const order: string[] = [];
  assert.equal(contended(), true, 'every slot is taken');
  const c = acquire(signal).then((release) => (order.push('c'), release));
  const d = acquire(signal).then((release) => (order.push('d'), release));
  await turn();
  assert.deepEqual(order, []);
  assert.equal(contended(), true, 'and others are waiting');
  a();
  a(); // a second release of the same lease is ignored
  const releaseC = await c;
  await turn();
  assert.deepEqual(order, ['c']);
  b();
  (await d)();
  releaseC();
  assert.deepEqual(order, ['c', 'd']);
  // Both slots are free again.
  assert.equal(contended(), false);
  (await acquire(signal))();
  (await acquire(signal))();
});
test('an aborted wait leaves the queue without taking a slot', async () => {
  const { acquire } = createSlots(1);
  const held = await acquire(new AbortController().signal);
  const cancelled = new AbortController();
  const waiting = acquire(cancelled.signal);
  const next = acquire(new AbortController().signal);
  cancelled.abort();
  await assert.rejects(waiting, { name: 'AbortError' });
  held();
  (await next)();
  const already = new AbortController();
  already.abort();
  await assert.rejects(acquire(already.signal), { name: 'AbortError' });
});

test('a narrowing limit is honoured as slots free, without reordering', async () => {
  let width = 4,
    active = 0,
    peak = 0;
  const seen: number[] = [];
  const peaks: number[] = [];
  for await (const { result } of orderedCaseResults(
    [0, 1, 2, 3, 4, 5, 6, 7],
    async (n) => {
      peak = Math.max(peak, ++active);
      await turn();
      active--;
      return n;
    },
    () => width,
  )) {
    seen.push(result);
    peaks.push(peak);
    if (result === 1) ((width = 2), (peak = 0));
  }
  assert.deepEqual(seen, [0, 1, 2, 3, 4, 5, 6, 7]);
  assert.equal(peaks[0], 4, 'idle: four in flight');
  // Cases started before narrowing finish; nothing new starts beyond two.
  assert.ok(peaks.at(-1)! <= 3);
});

test('a full runner narrows a new submission before its first case waits', async () => {
  const { acquire, contended } = createSlots(4);
  const signal = new AbortController().signal;
  const held = await Promise.all([0, 1, 2, 3].map(() => acquire(signal)));
  let started = 0;
  const run = (async () => {
    for await (const _ of orderedCaseResults(
      [0, 1, 2, 3, 4, 5],
      async (n) => {
        started++;
        (await acquire(signal))();
        return n;
      },
      () => (contended() ? 2 : 4),
    )) {
    }
  })();
  await turn();
  assert.equal(started, 2, 'two in flight while every slot is busy');
  for (const release of held) release();
  await run;
  assert.equal(started, 6);
});

void test('重复评测只启动一次，保持各自序号，不跨提交或不同答案复用', async () => {
  const rows = ['A', 'B', 'A', 'A', 'A'].map((input, i) => ({
    input,
    expectedOutput: i === 3 ? 'y' : 'x',
    ordinal: i,
  }));
  let starts = 0;
  const run = async () => ++starts;
  const execute = shareRepeatedRuns(rows, run, () => 1024);
  const seen = [];
  for await (const { item, result } of orderedCaseResults(rows, execute, 3)) {
    seen.push([item.ordinal, result]);
  }
  assert.deepEqual(seen, [
    [0, 1],
    [1, 2],
    [2, 1],
    [3, 3],
    [4, 1],
  ]);
  assert.equal(await shareRepeatedRuns(rows, run, () => 1024)(rows[0]), 4);
  const limited = shareRepeatedRuns(rows, run, () => 8 * 1024 * 1024);
  assert.notEqual(await limited(rows[0]), await limited(rows[2]));
});
