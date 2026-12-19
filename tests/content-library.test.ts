import assert from 'node:assert/strict';
import { after, test } from 'node:test';
import { mkdtempSync, mkdirSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { execFileSync } from 'node:child_process';

const folder = mkdtempSync(join(tmpdir(), 'cswork-content-'));
process.env.DATABASE_PATH = join(folder, 'app.sqlite');
execFileSync(process.execPath, ['scripts/migrate.mjs'], { env: process.env });

// Parsed items as the import parsers write them.
const parsed = join(folder, 'prachub', 'parsed');
mkdirSync(parsed, { recursive: true });
const item = (o: Record<string, unknown>) => ({
  summary: null, company: null, role: null, category: null, difficulty: null, round: null,
  seniority: null, tags: [], publishedAt: '2026-09-01', updatedAt: null, relations: [],
  extra: {}, sourceUrl: 'https://example.test', partial: false, ...o,
});
const lines = (rows: object[]) => rows.map((r) => JSON.stringify(r)).join('\n') + '\n';
writeFileSync(join(parsed, 'coding-questions.jsonl'), lines([
  item({ id: 'cq-lru', type: 'coding_question', slug: 'lru', title: 'Implement an LRU cache', body: 'Design a **cache** with eviction.', company: { slug: 'airbnb', name: 'Airbnb' }, difficulty: 'medium', role: 'Software Engineer', extra: { samples: [{ input: '2', output: '1' }] } }),
  item({ id: 'cq-two-sum', type: 'coding_question', slug: 'two-sum', title: 'Two Sum', body: 'Find two numbers.', company: { slug: 'amazon', name: 'Amazon' }, difficulty: 'easy' }),
]));
writeFileSync(join(parsed, 'interview-questions.jsonl'), lines([
  item({
    id: 'iq-topk', type: 'interview_question', slug: 'topk', title: 'Design a top-k ranking system',
    titleZh: '设计排行榜', summaryZh: '堆排序', company: { slug: 'uber', name: 'Uber' },
    difficulty: 'hard', round: 'Onsite', publishedAt: '2026-09-05',
    body: 'Ranking with heaps. [Guide](/interview-guide/acme-swe) [notes](/resources) [answer](/coding-questions/lru)',
    extra: { bodyZh: '[概念](/concepts/ab)', faq: [{ q: 'More?', a: '[reference](/resources/sum)' }] },
    relations: [
      { kind: 'guide', slug: 'acme-swe' }, { kind: 'concept', slug: 'ab' }, { kind: 'algorithm', slug: 'binary-search' },
      { kind: 'article', slug: 'sum' }, { kind: 'cheatsheet', slug: 'notes' },
      { kind: 'experience', slug: 'amazon-oa' }, { kind: 'question', slug: 'lru' },
    ],
  }),
  item({ id: 'iq-copy', type: 'interview_question', slug: 'archive-copy', title: 'Related question', body: 'Duplicate.' }),
  item({ id: 'iq-lru-again', type: 'interview_question', slug: 'lru-again', title: 'LRU cache again', body: 'Same as the OA one.' }),
  item({ id: 'iq-topk-copy', type: 'interview_question', slug: 'topk-copy', title: 'LRU cache, third copy', body: 'Same again.' }),

]));
writeFileSync(join(parsed, 'experiences.jsonl'), lines([
  item({ id: 'ex-amazon-oa', type: 'experience', slug: 'amazon-oa', title: 'Amazon SDE OA', body: 'Two questions: [LRU](https://prachub.com/coding-questions/lru), [plans](https://prachub.com/pricing). ![chart](https://ik.imagekit.io/x/a.png) ![gone](https://ik.imagekit.io/x/b.png) Code `arr[i](/x)` stays. [Guide](https://PracHub.com/interview-guide/google-swe "Google") https://prachub.com/companies/airbnb/x ![v](https://ik.imagekit.io/x/a.png?tr=w-100) [same](/interview-questions/lru) [SWE](/positions/software-engineer) [all](https://prachub.com/questions)', company: { slug: 'amazon', name: 'Amazon' }, relations: [{ kind: 'question', slug: 'lru' }, { kind: 'question', slug: 'missing' }], extra: { result: 'Offer' } }),
  item({ id: 'ex-uber-onsite', type: 'experience', slug: 'uber-onsite', title: 'Uber onsite', body: 'Four rounds.', company: { slug: 'uber', name: 'Uber' }, publishedAt: '2026-08-01', extra: { result: 'Rejected', rounds: ['Online Assessment', 'Onsite'], date: '2026-03-13', dateBasis: 'interview' } }),
  // The report's date is not the interview's; no outcome is no outcome.
  item({ id: 'ex-uber-screen', type: 'experience', slug: 'uber-screen', title: 'Uber screen', body: 'One round.', company: { slug: 'uber', name: 'Uber' }, publishedAt: '2026-08-02', extra: { result: null, rounds: ['Technical Screen'], date: '2026-07-01', dateBasis: 'source_report' } }),
  // Shared last, interviewed long ago.
  item({ id: 'ex-uber-old', type: 'experience', slug: 'uber-old', title: 'Uber loop from last year', body: 'Old loop.', company: { slug: 'uber', name: 'Uber' }, publishedAt: '2026-09-20', extra: { result: null, rounds: [], date: '2025-01-05', dateBasis: 'interview' } }),
]));
writeFileSync(join(parsed, 'courses.jsonl'), lines([
  item({ id: 'co-sd', type: 'course', slug: 'sd', title: 'System design basics', body: 'Course intro.' }),
]));
writeFileSync(join(parsed, 'guides.jsonl'), lines([
  item({ id: 'gd-acme-swe', type: 'guide', slug: 'acme-swe', title: 'Acme Developer Interview Guide', body: 'Template text about idempotency.', company: { slug: 'acme', name: 'Acme' } }),
  item({ id: 'gd-google-swe', type: 'guide', slug: 'google-swe', title: 'Google Software Engineer Interview Guide', body: 'Taken down.', company: { slug: 'google', name: 'Google' } }),
]));
writeFileSync(join(parsed, 'cheatsheets.jsonl'), lines([
  item({ id: 'ch-notes', type: 'cheatsheet', slug: 'notes', title: 'Cheatsheet', body: 'Archived notes.' }),
]));
writeFileSync(join(parsed, 'articles.jsonl'), lines([
  item({ id: 'ar-googleyness', type: 'article', slug: 'googleyness', title: 'Googleyness questions', body: 'Taken down by title.' }),
  item({ id: 'ar-copy', type: 'article', slug: 'copy', title: 'Behavioral questions', body: 'A copy of a taken-down article.' }),
  item({ id: 'ar-sum', type: 'article', slug: 'sum', title: 'Sum it', body: 'Compute $$\\sum_{i=1}^{n} i$$ and see [`lru` cache](/coding-questions/lru).' }),
  item({ id: 'ar-price', type: 'article', slug: 'price', title: 'Price it', body: 'Plans cost $100 and $200 a month.' }),
]));
writeFileSync(join(parsed, 'concepts.jsonl'), lines([
  // The source's summary is the body's opening cut mid-word.
  item({ id: 'cp-ab', type: 'concept', slug: 'ab', title: 'A/B testing', summary: 'Expect to demons', body: "![Diagram of a test](https://ik.imagekit.io/x/d.png)\n\n## What's being tested\n\nExpect to demonstrate depth in A/B testing: $p < 0.05$.", extra: { math: true } }),
]));
writeFileSync(join(parsed, 'algorithms-basics.jsonl'), lines([
  item({ id: 'al-binary-search', type: 'algorithm', slug: 'binary-search', title: 'Binary search', titleZh: '二分查找', summaryZh: '在有序区间里折半查找', body: 'Halve the range.', extra: { level: 'core', bodyZh: '每次把区间折半。', sourceTitle: '原站标题', sources: ['docs/basic/binary.md'] } }),
]));
writeFileSync(join(parsed, 'assets-map.json'), JSON.stringify({ 'https://ik.imagekit.io/x/a.png': '/content-assets/abc.png' }));
writeFileSync(join(folder, 'prachub', 'parsed', 'question-dupes.json'), JSON.stringify([
  { id: 'cq-two-sum', dupOf: { kind: 'library', id: 'lc-1', title: '两数之和' }, score: 0.97, method: 'title' },
  { id: 'cq-lru', dupOf: { kind: 'oa', id: 'oa-x', title: 'Wrong match' }, score: 0.5, method: 'text' },
]));
// A reviewer rejected the second automatic match and confirmed another one.
writeFileSync(join(parsed, 'question-dupes-reject.json'), JSON.stringify(['cq-lru']));
writeFileSync(join(parsed, 'question-dupes-manual.json'), JSON.stringify([
  { id: 'iq-copy', dupOf: { kind: 'prachub', id: 'ar-sum', title: 'Sum it' }, score: 1, method: 'manual' },
  { id: 'iq-lru-again', dupOf: { kind: 'oa', id: 'oa-lru', title: 'LRU', problem: 'oa-lru' }, score: 1, method: 'manual' },
  // The kept copy is taken down, so this copy is listed itself.
  { id: 'ar-copy', dupOf: { kind: 'prachub', id: 'ar-googleyness' }, score: 1, method: 'manual' },
  // A chain (topk -> lru-again -> OA) resolves to the end; a cycle keeps the item it returns to.
  { id: 'iq-topk-copy', dupOf: { kind: 'prachub', id: 'iq-lru-again' }, score: 1, method: 'manual' },
]));
const contentDb = join(folder, 'content.sqlite');
const built = execFileSync(process.execPath, ['scripts/content-import/prachub/build-content-db.mjs', contentDb], {
  env: { ...process.env, PRACHUB_DIR: join(folder, 'prachub') },
}).toString();
const coding = JSON.parse(built).counts.find((c: { type: string }) => c.type === 'coding_question');
assert.deepEqual([coding.n, coding.listed], [2, 1]); // two-sum is kept but not listed

process.env.CONTENT_DATABASE_PATH = contentDb;
const { handleContent, library } = await import('../lib/server/content-library');
const get = async (path: string) => {
  const url = new URL(`http://localhost/api/content/${path}`);
  const response = await handleContent(new Request(url), null, url.pathname.split('/').slice(3));
  return response.json();
};
const status = (code: number) => (e: unknown) =>
  !!e && typeof e === 'object' && 'status' in e && (e as { status: number }).status === code;

after(() => rmSync(folder, { recursive: true, force: true }));

void test('an unpublished library answers empty lists instead of failing', async (context) => {
  process.env.CONTENT_DATABASE_PATH = join(folder, 'missing.sqlite');
  context.after(() => { process.env.CONTENT_DATABASE_PATH = contentDb; });
  assert.deepEqual((await get('list?type=questions')).items, []);
  await assert.rejects(get('item?type=questions&slug=lru'), status(404));
  await assert.rejects(get('list?type=algorithm'), status(404));
});

void test('lists, filters, search and facets; duplicates stay out of lists', async () => {
  const all = await get('list?type=questions');
  assert.deepEqual(all.items.map((i: { slug: string }) => i.slug), ['topk', 'lru']); // newest first; two-sum is a duplicate
  assert.equal(all.total, 2);
  assert.deepEqual(all.facets.companies.map((c: { value: string }) => c.value).sort(), ['airbnb', 'uber']);
  assert.equal(all.facets.companyTotal, 2);
  assert.equal((await get('list?type=questions&company=airbnb')).items[0].slug, 'lru');
  assert.equal((await get('list?type=questions&difficulty=hard')).items[0].slug, 'topk');
  assert.equal((await get('list?type=questions&kind=coding_question')).total, 1);
  assert.equal((await get('item?type=questions&slug=lru-again')).dupOf.problem, 'oa-lru');
  assert.equal((await get('item?type=questions&slug=topk-copy')).dupOf.id, 'oa-lru');
  assert.equal((await get('list?type=questions&q=eviction')).items[0].slug, 'lru');
  assert.equal((await get('list?type=search&q=googleyness')).total, 0);
  assert.equal((await get('list?type=experience')).items[0].company.name, 'Amazon');
  await assert.rejects(get('list?type=secret'), status(400));
  await assert.rejects(get('list?type=constructor'), status(400));
  assert.equal((await get('list?type=questions&page=1.5')).page, 1);
  // Short words match whole words only; longer ones also match as a prefix.
  assert.equal((await get('list?type=questions&q=ca')).total, 0);
  assert.equal((await get('list?type=questions&q=cac')).items[0].slug, 'lru');
});

void test('the offline import still preserves the source material and its formatting', () => {
  const archive = library()!.prepare('SELECT * FROM items WHERE id=?');
  const getRow = (id: string) => archive.get(id) as {
    extra: string; body: string; summary: string; dup_of: string | null; title_zh: string; summary_zh: string; level: string;
  };
  const sum = getRow('ar-sum');
  assert.equal(JSON.parse(sum.extra).math, true);
  assert.match(sum.body, /\[`lru` cache\]\(\/\?view=content&type=coding_question&slug=lru\)/);
  assert.equal(JSON.parse(getRow('ar-price').extra).math, undefined);
  assert.equal(archive.get('gd-google-swe'), undefined);
  assert.equal(archive.get('ar-googleyness'), undefined);
  assert.equal(getRow('ar-copy').dup_of, null);
  const tutorial = getRow('al-binary-search');
  assert.equal(tutorial.title_zh, '二分查找');
  assert.equal(tutorial.summary_zh, '在有序区间里折半查找');
  assert.equal(tutorial.level, 'core');
  assert.deepEqual(JSON.parse(tutorial.extra), { bodyZh: '每次把区间折半。', level: 'core' });
  assert.equal(getRow('cp-ab').summary, 'Expect to…');
  assert.equal(JSON.parse(getRow('cp-ab').extra).math, true);
});

void test('retired content stays out of all lists, searches, statistics and details even in an old database', async () => {
  const retired = { algorithm: 'binary-search', guide: 'acme-swe', article: 'sum', concept: 'ab', cheatsheet: 'notes' };
  for (const [type, slug] of Object.entries(retired)) {
    assert.ok(library()!.prepare('SELECT 1 FROM items WHERE type=? AND slug=?').get(type, slug));
    await assert.rejects(get(`list?type=${type}`), status(404));
    await assert.rejects(get(`item?type=${type}&slug=${slug}`), status(404));
    await assert.rejects(get(`list?type=search&kind=${type}`), status(404));
    await assert.rejects(get(`item?type=search&slug=${slug}`), status(404));
  }
  for (const sort of ['new', 'popular', 'hot']) {
    const search = await get(`list?type=search&sort=${sort}`);
    assert.equal(search.total, 6);
    assert.equal(search.facets.total, 6);
    assert.equal(search.facets.companyTotal, 3);
    assert.ok(search.items.every((r: { type: string }) => !Object.hasOwn(retired, r.type)));
    // The index in an older archive still includes links to the guide within an interview question.
    const matches = await get(`list?type=search&sort=${sort}&q=acme`);
    assert.deepEqual(matches.items.map((r: { slug: string }) => r.slug), ['topk']);
    for (const term of ['Binary', 'Developer', 'Archived', 'Compute', 'testing', '二分', '折半']) {
      assert.equal((await get(`list?type=search&sort=${sort}&q=${encodeURIComponent(term)}`)).total, 0, term);
    }
  }
  const search = (text: string) => get(`list?type=search&q=${encodeURIComponent(text)}`);
  assert.equal((await search('排行 ranking')).items[0].slug, 'topk');
  assert.equal((await search('排行榜 堆排序')).total, 1);
  assert.equal((await search('排行%')).total, 0);
  const stats = await get('stats');
  assert.deepEqual(stats.counts, { coding_question: 1, interview_question: 1, experience: 4 });
  assert.equal(stats.companies, 3);
});

void test('detail resolves relations and points duplicates at our own problem', async () => {
  const exp = await get('item?type=experience&slug=amazon-oa');
  assert.equal(exp.extra.result, 'Offer');
  // Links point inside CSWORK, images at our own copies; unknown pages keep only their text.
  assert.equal(
    exp.body,
    // Images without a published copy are left out (cover art, logos); links point only at pages
    // that exist, under their real type, and list pages map to filtered lists.
    'Two questions: [LRU](/?view=content&type=coding_question&slug=lru), [plans](#). ![chart](/content-assets/abc.png) ' +
      ' Code `arr[i](/x)` stays. [Guide](#) [link](/?view=questions&company=airbnb)  [same](/?view=content&type=coding_question&slug=lru)' +
      ' [SWE](/?view=questions&role=Software%20Engineer) [all](/?view=questions)',
  );
  assert.deepEqual(exp.relations.map((r: { slug: string }) => r.slug), ['lru']); // the missing one is dropped
  const dup = await get('item?type=questions&slug=two-sum');
  assert.deepEqual(dup.dupOf, { kind: 'library', id: 'lc-1', title: '两数之和' });
  const topk = await get('item?type=interview_question&slug=topk');
  assert.deepEqual(topk.relations.map((r: { slug: string }) => r.slug), ['amazon-oa', 'lru']);
  assert.equal(topk.body, 'Ranking with heaps. [Guide](#) [notes](#) [answer](/?view=content&type=coding_question&slug=lru)');
  assert.equal(topk.extra.bodyZh, '[概念](#)');
  assert.equal(topk.extra.faq[0].a, '[reference](#)');
  assert.equal((await get('item?type=questions&slug=archive-copy')).dupOf, null);
  await assert.rejects(get('item?type=course&slug=sd'), status(400));
  await assert.rejects(get('item?type=questions&slug=nope'), status(404));
});

void test('experiences carry outcome, rounds and interview date; outcome filter and facet', async () => {
  type Row = { slug: string; result?: string | null; rounds?: string[]; interviewDate?: string | null };
  const list = await get('list?type=experience');
  const bySlug = new Map<string, Row>(list.items.map((i: Row) => [i.slug, i]));
  assert.deepEqual(
    [bySlug.get('uber-onsite')?.result, bySlug.get('uber-onsite')?.rounds, bySlug.get('uber-onsite')?.interviewDate],
    ['Rejected', ['Online Assessment', 'Onsite'], '2026-03-13'],
  );
  // A report date is not shown as the interview date; a missing outcome stays missing.
  assert.deepEqual([bySlug.get('uber-screen')?.result, bySlug.get('uber-screen')?.interviewDate], [null, null]);
  assert.deepEqual([bySlug.get('amazon-oa')?.result, bySlug.get('amazon-oa')?.rounds], ['Offer', []]);
  // Counts of reports per outcome for the filter menu (no rates).
  assert.deepEqual(
    list.facets.results.map((f: { value: string; n: number }) => [f.value, f.n]).sort(),
    [['Offer', 1], ['Rejected', 1]],
  );
  // By when it happened (interview date, else the report's date, else publication); ?sort=new by publication.
  assert.deepEqual(list.items.map((i: Row) => i.slug), ['amazon-oa', 'uber-screen', 'uber-onsite', 'uber-old']);
  assert.deepEqual(
    (await get('list?type=experience&sort=new')).items.map((i: Row) => i.slug),
    ['uber-old', 'amazon-oa', 'uber-screen', 'uber-onsite'],
  );
  assert.deepEqual((await get('list?type=experience&result=Offer')).items.map((i: Row) => i.slug), ['amazon-oa']);
  assert.equal((await get('list?type=experience&result=Offer&company=uber')).total, 0);
  assert.equal((await get('list?type=experience&result=Withdrew')).total, 0);
  // Searching keeps the facts too.
  assert.equal((await get('list?type=experience&q=rounds')).items[0].result, 'Rejected');
  // Questions have neither the facet nor the fields.
  const questions = await get('list?type=questions');
  assert.deepEqual(questions.facets.results, []);
  assert.equal('result' in questions.items[0], false);
  const detail = await get('item?type=experience&slug=uber-onsite');
  assert.deepEqual([detail.result, detail.rounds, detail.interviewDate], ['Rejected', ['Online Assessment', 'Onsite'], '2026-03-13']);
  // No judgeable problem or mock for Uber in an empty judge: no practice card.
  assert.equal(detail.companyPractice, null);
  assert.equal((await get('item?type=coding_question&slug=lru')).companyPractice, null);
});
