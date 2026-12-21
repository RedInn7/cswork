import assert from 'node:assert/strict';
import test from 'node:test';
import { readFileSync } from 'node:fs';
import { createOaLibrary, handleOaLibrary } from '../lib/server/oa-library';

const fixture = () => ({
  schemaVersion: 1,
  source: {
    repository: 'https://github.com/RedInn7/OA-Master',
    commit: 'a'.repeat(40),
    origin: 'https://oamaster.com',
  },
  companies: [{ slug: 'meta', name: 'Meta', count: 35 }],
  items: Array.from({ length: 35 }, (_, index) => ({
    id: `oa-meta-${index + 1}`,
    companySlug: 'meta',
    companyName: 'Meta',
    number: index + 1,
    title: `题目 ${index + 1}`,
    sourceUrl: `https://oamaster.com/docs/companies/meta#${index + 1}-title`,
    languages: ['python'],
    statement: 'STATEMENT-SENTINEL',
    explanation: 'SOLUTION-SENTINEL',
    solutions: [{ language: 'python', code: 'PRIVATE-CODE-SENTINEL' }],
    contentHash: 'b'.repeat(64),
  })),
});
void test('OA library paginates and searches metadata without leaking bodies or enabling judging', () => {
  const library = createOaLibrary(fixture());
  const list = library.list(new URLSearchParams());
  const catalog = library.catalog(new Map([['oa-meta-1', { tags: ['OA', 'Meta', '计数'], difficulty: '简单' }]]));
  assert.equal(catalog.length, 35);
  assert.equal(catalog[0].judgeStatus, 'ready');
  assert.deepEqual(catalog[0].tags, ['计数']);
  assert.equal(catalog[1].judgeStatus, 'reading_only');
  assert(!JSON.stringify(catalog).includes('SENTINEL'));
  assert.equal(list.total, 35);
  assert.equal(list.items.length, 30);
  assert.equal(library.list(new URLSearchParams('page=2')).items.length, 5);
  assert.equal(
    library.list(new URLSearchParams('q=题目%2035&company=meta')).total,
    1,
  );
  assert.equal(library.list(new URLSearchParams('q=%25')).total, 0);
  assert.equal(library.list(new URLSearchParams('page=-1')).page, 1);
  assert.equal(library.list(new URLSearchParams('page=99999')).items.length, 0);
  assert.throws(() => library.list(new URLSearchParams('company=unknown')));
  assert(!JSON.stringify(list).includes('SENTINEL'));
  assert(
    list.items.every(
      (item) =>
        item.judgeStatus === 'reading_only' && !('judgeProblemId' in item),
    ),
  );
});
void test('statement never exposes imported reference solutions', () => {
  const library = createOaLibrary(fixture());
  const detail = library.detail('oa-meta-1');
  assert.equal(detail.statement, 'STATEMENT-SENTINEL');
  assert(!JSON.stringify(detail).includes('SOLUTION-SENTINEL'));
  assert(!JSON.stringify(detail).includes('PRIVATE-CODE-SENTINEL'));
  assert.throws(() => library.solution('oa-meta-1'), { status: 409 });
  for (const id of ['lc-1', '../catalog.json', 'oa-meta-999']) {
    assert.throws(() => library.detail(id));
    assert.throws(() => library.solution(id));
  }
});
void test('OA source identity rejects external URLs, credentials, duplicates and count drift', () => {
  for (const url of [
    'https://evil.test/docs/companies/meta',
    'https://user@oamaster.com/docs/companies/meta',
    'https://oamaster.com/docs/companies/google',
  ]) {
    const value = fixture();
    value.items[0].sourceUrl = url;
    assert.throws(() => createOaLibrary(value));
  }
  const duplicate = fixture();
  duplicate.items[1].id = duplicate.items[0].id;
  assert.throws(() => createOaLibrary(duplicate));
  const count = fixture();
  count.companies[0].count = 1;
  assert.throws(() => createOaLibrary(count));
});
void test('anonymous OA solution requests are denied before loading content', async () => {
  // The catalogue and statements are public; reference solutions stay behind sign-in.
  await assert.rejects(
    handleOaLibrary(
      new Request('https://cswork.test/api/oj/oa-library'),
      null,
      ['oa-meta-1', 'solution'],
    ),
    { status: 401 },
  );
});
void test('checked-in OA catalog is complete and valid', () => {
  const catalog = JSON.parse(
    readFileSync('content/oa-master/catalog.json', 'utf8'),
  );
  const library = createOaLibrary(catalog);
  assert(catalog.items.length > 1000);
  assert.equal(library.list(new URLSearchParams()).total, catalog.items.length);
});

void test('Stripe stages link only to an available source-matched combined exercise without claiming individual readiness', () => {
  const catalog = JSON.parse(
    readFileSync('content/oa-master/catalog.json', 'utf8'),
  );
  const library = createOaLibrary(catalog);
  const ready = new Set(['oa-stripe-17']);
  for (const id of ['oa-stripe-14', 'oa-stripe-15', 'oa-stripe-16']) {
    assert.equal(library.detail(id).relatedPractice, undefined);
    const detail = library.detail(id, ready);
    assert.equal(detail.judgeStatus, 'reading_only');
    assert.equal(detail.judgeProblemId, undefined);
    assert.equal(detail.relatedPractice?.problemId, 'oa-stripe-17');
    assert.match(detail.relatedPractice!.description, /未单独评测/);
    assert.match(detail.relatedPractice!.description, /带时间戳/);
    assert.throws(() => library.solution(id), { status: 409 });
    assert.equal(
      library.detail(id, new Set([...ready, id])).relatedPractice,
      undefined,
    );
  }
  assert.equal(
    library.detail('oa-stripe-17', ready).relatedPractice,
    undefined,
  );
  const judged = library.list(
    new URLSearchParams('company=stripe&ready=1'),
    ready,
  );
  assert.deepEqual(
    judged.items.map((item) => item.id),
    ['oa-stripe-17'],
  );
  assert.equal(library.detail('oa-meta-1', ready).relatedPractice, undefined);
  for (const changedId of ['oa-stripe-14', 'oa-stripe-17']) {
    const changed = structuredClone(catalog);
    changed.items.find(
      (item: { id: string }) => item.id === changedId,
    ).contentHash = '0'.repeat(64);
    assert.equal(
      createOaLibrary(changed).detail('oa-stripe-14', ready).relatedPractice,
      undefined,
    );
  }
});
void test('companies in HIDDEN_COMPANIES leave the list, the company menu, details and solutions', () => {
  const library = createOaLibrary(fixture());
  process.env.HIDDEN_COMPANIES = 'meta, Not A Slug';
  try {
    const list = library.list(new URLSearchParams());
    assert.equal(list.total, 0);
    assert.deepEqual(list.companies, []);
    assert.deepEqual(library.catalog(new Map()), []);
    assert.throws(() => library.list(new URLSearchParams('company=meta')), { status: 400 });
    assert.throws(() => library.detail('oa-meta-1'), { status: 404 });
    assert.throws(() => library.solution('oa-meta-1'), { status: 404 });
  } finally {
    delete process.env.HIDDEN_COMPANIES;
  }
  assert.equal(library.list(new URLSearchParams()).total, 35); // back once cleared
});
void test('OA library lists topics and kinds, and filters by topic with counts that follow the other filters', () => {
  const topics = (id: string) => {
    const n = Number(id.split('-').pop());
    return n > 30
      ? undefined
      : {
          t: n % 2 ? ['greedy-scheduling', 'hash-counting'] : ['hash-counting'],
          d: 'easy' as const,
          k: n === 2 ? ('mcq' as const) : ('coding' as const),
        };
  };
  const library = createOaLibrary(fixture(), { topics });
  const all = library.list(new URLSearchParams());
  assert.deepEqual(all.topics, [
    { slug: 'hash-counting', count: 30 },
    { slug: 'greedy-scheduling', count: 15 },
  ]);
  assert.deepEqual(all.items[0].topics, ['greedy-scheduling', 'hash-counting']);
  assert.equal(all.items[0].kind, undefined, 'coding problems carry no kind');
  assert.equal(all.items[1].kind, 'mcq');
  assert.deepEqual(all.items[30 - 1].topics, ['hash-counting']);
  const greedy = library.list(new URLSearchParams('topic=greedy-scheduling'));
  assert.equal(greedy.total, 15);
  assert(greedy.items.every((item) => item.topics.includes('greedy-scheduling')));
  // Counts ignore the topic itself but follow the search.
  assert.deepEqual(greedy.topics, all.topics);
  assert.deepEqual(
    library.list(new URLSearchParams('topic=greedy-scheduling&q=题目%2031')).topics,
    [],
  );
  assert.equal(library.list(new URLSearchParams('q=题目%201&topic=hash-counting')).total, 11);
  // Unknown topics (old or mistyped links) filter nothing rather than failing.
  for (const value of ['made-up', '__proto__', 'constructor'])
    assert.equal(library.list(new URLSearchParams({ topic: value })).total, 35);
  assert.deepEqual(library.detail('oa-meta-2').topics, ['hash-counting']);
  assert.equal(library.detail('oa-meta-2').kind, 'mcq');
  assert.deepEqual(library.detail('oa-meta-33').topics, []);
  // The checked-in estimates cover the real catalog.
  const real = createOaLibrary(JSON.parse(readFileSync('content/oa-master/catalog.json', 'utf8')));
  const page = real.list(new URLSearchParams('topic=sql&ready=0'));
  assert(page.total > 0 && page.items.every((item) => item.topics.includes('sql')));
});
void test('OA list filters by progress, sorts newest first, counts this week and picks an unsolved judgeable problem', () => {
  const library = createOaLibrary(fixture());
  const ready = new Set(['oa-meta-1', 'oa-meta-2', 'oa-meta-3', 'oa-meta-4']);
  const progress = new Map([
    ['oa-meta-1', 'solved' as const],
    ['oa-meta-2', 'attempted' as const],
    ['oa-meta-9', 'attempted' as const],
  ]);
  const day = 24 * 3600 * 1000;
  const now = 100 * day;
  const addedAt = new Map([
    ['oa-meta-1', now - 30 * day],
    ['oa-meta-2', now - 2 * day],
    ['oa-meta-3', now - 1 * day],
    ['oa-meta-4', now - 8 * day],
  ]);
  const list = (query: string) =>
    library.list(new URLSearchParams(query), ready, { progress, addedAt, now });
  const ids = (query: string) => list(query).items.map((item) => item.id);
  assert.deepEqual(ids('status=solved'), ['oa-meta-1']);
  assert.deepEqual(ids('status=attempted'), ['oa-meta-2', 'oa-meta-9']);
  assert.equal(list('status=todo').total, 34);
  assert.equal(list('status=bogus').total, 35, 'unknown statuses filter nothing');
  assert.equal(library.list(new URLSearchParams('status=solved'), ready).total, 0, 'guests have solved nothing');
  // Newest first; problems without a publish time keep catalog order after them.
  assert.deepEqual(ids('sort=new').slice(0, 5), ['oa-meta-3', 'oa-meta-2', 'oa-meta-4', 'oa-meta-1', 'oa-meta-5']);
  assert.equal(list('sort=new').items[0].addedAt, now - day);
  assert.equal(list('').newThisWeek, 2);
  assert.equal(list('company=meta&status=solved').newThisWeek, 2, 'the banner is site-wide');
  // Pick one: only judgeable, unsolved, within the filters; null when none is left.
  assert.equal('random' in list(''), false);
  const picks = new Set<string | null>();
  for (const r of [0, 0.34, 0.67, 0.99])
    picks.add(library.list(new URLSearchParams('random=1'), ready, { progress, addedAt, now, random: () => r }).random ?? null);
  assert.deepEqual([...picks].sort(), ['oa-meta-2', 'oa-meta-3', 'oa-meta-4']);
  assert.equal(list('random=1&q=题目%203').random, 'oa-meta-3');
  assert.equal(list('random=1&status=solved').random, null);
  assert.equal(library.list(new URLSearchParams('random=1')).random, null, 'nothing judgeable');
});
