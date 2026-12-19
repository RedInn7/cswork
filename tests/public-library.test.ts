import assert from 'node:assert/strict';
import { after, test, mock } from 'node:test';
import {
  mkdtempSync,
  rmSync,
  existsSync,
  copyFileSync,
  renameSync,
} from 'node:fs';
import { join } from 'node:path';
import { tmpdir } from 'node:os';
import Database from 'better-sqlite3';
import { createElement } from 'react';
import { renderToStaticMarkup } from 'react-dom/server';
import {
  PUBLIC_LIBRARY_TYPES,
  isPublicLibraryType,
  parsePublicLibraryQuery,
  publicLibraryList,
  publicLibraryItem,
  publicLibraryEntries,
  publicLibraryCount,
  publicLibraryPath,
  publicLibraryListPath,
  publicLibraryDescription,
} from '../lib/server/public-library';
import { register } from 'node:module';
// Diagrams in the markdown import their stylesheet; tests load stylesheets as nothing.
register(
  `data:text/javascript,${encodeURIComponent("export async function load(u,c,n){if(u.endsWith('.css'))return {format:'module',source:'',shortCircuit:true};return n(u,c);}")}`,
  import.meta.url,
);
const { PublicLibraryMarkdown } = await import('../app/library/markdown');
const removed = ['algorithm', 'guide', 'article', 'concept', 'cheatsheet'];

const folder = mkdtempSync(join(tmpdir(), 'cswork-public-library-'));
const previousPath = process.env.CONTENT_DATABASE_PATH;
const previousHidden = process.env.HIDDEN_COMPANIES;
const previousUserPath = process.env.DATABASE_PATH;
process.env.DATABASE_PATH = join(
  folder,
  'must-not-create-user-database.sqlite',
);
process.env.CONTENT_DATABASE_PATH = join(folder, 'missing.sqlite');
delete process.env.HIDDEN_COMPANIES;
after(() => {
  if (previousPath === undefined) delete process.env.CONTENT_DATABASE_PATH;
  else process.env.CONTENT_DATABASE_PATH = previousPath;
  if (previousHidden === undefined) delete process.env.HIDDEN_COMPANIES;
  else process.env.HIDDEN_COMPANIES = previousHidden;
  if (previousUserPath === undefined) delete process.env.DATABASE_PATH;
  else process.env.DATABASE_PATH = previousUserPath;
  rmSync(folder, { recursive: true, force: true });
});

void test('missing public library is empty and never creates application or content databases', () => {
  assert.deepEqual(publicLibraryList({ page: 1 }), {
    items: [],
    total: 0,
    pages: 1,
  });
  assert.equal(publicLibraryList({ page: 2 }), null);
  assert.equal(publicLibraryItem('coding_question', 'binary-search'), null);
  assert.deepEqual(publicLibraryEntries(), []);
  assert.equal(publicLibraryCount(), 0);
  assert.equal(existsSync(process.env.DATABASE_PATH!), false);
  assert.equal(existsSync(process.env.CONTENT_DATABASE_PATH!), false);
});

void test('query validation rejects malformed types, repeated params, invalid and excessive pages', () => {
  assert.deepEqual(parsePublicLibraryQuery({}), { type: undefined, page: 1 });
  assert.deepEqual(parsePublicLibraryQuery({ type: 'coding_question', page: '2' }), {
    type: 'coding_question',
    page: 2,
  });
  for (const params of [
    { type: 'constructor' },
    { type: 'course' },
    { type: ['coding_question'] },
    ...removed.map((type) => ({ type })),
    ...removed.map((type) => ({ type, view: 'recent' })),
    { page: ['1'] },
    ...['0', '-1', '1.5', 'NaN', '01', '10000000', '1e2', ''].map((page) => ({
      page,
    })),
  ])
    assert.equal(parsePublicLibraryQuery(params), null);
  assert.equal(publicLibraryList({ page: -1 }), null);
  assert.equal(publicLibraryList({ page: Infinity }), null);
  assert.equal(
    publicLibraryListPath({ type: 'coding_question', page: 1 }),
    '/library?type=coding_question',
  );
  assert.equal(publicLibraryListPath({ page: 2 }), '/library?page=2');
  assert.equal(
    publicLibraryPath('coding_question', 'binary-search'),
    '/library/coding_question/binary-search',
  );
});

void test('only complete, listed, nonduplicate public material is reachable and included in sitemap batches', () => {
  const path = join(folder, 'content.sqlite');
  const db = new Database(path);
  db.exec(`CREATE TABLE items(type TEXT,slug TEXT,title TEXT,summary TEXT,company_slug TEXT,company_name TEXT,
    updated_at TEXT,published_at TEXT,listed INTEGER,partial INTEGER,dup_of TEXT,body TEXT,extra TEXT)`);
  const insert = db.prepare(
    'INSERT INTO items VALUES (@type,@slug,@title,@summary,@company_slug,@company_name,@updated_at,@published_at,@listed,@partial,@dup_of,@body,@extra)',
  );
  const add = (row: Record<string, unknown>) =>
    insert.run({
      type: 'coding_question',
      slug: 'binary-search',
      title: 'Binary search',
      summary: 'Halve the range.',
      company_slug: null,
      company_name: null,
      updated_at: null,
      published_at: '2026-10-01',
      listed: 1,
      partial: 0,
      dup_of: null,
      body: 'Search a **sorted** array.',
      extra: '{}',
      ...row,
    });
  for (let index = 0; index < 25; index++)
    add({ slug: `lesson-${String(index).padStart(2, '0')}` });
  add({ slug: 'hidden', listed: 0 });
  add({ slug: 'partial', partial: 1 });
  add({ slug: 'duplicate', dup_of: '{"kind":"library"}' });
  add({ slug: 'paid-course', type: 'course' });
  add({ slug: '../unsafe' });
  add({ slug: 'broken-title', title: ' ' });
  for (const type of removed) add({ type, slug: 'previously-listed' });
  add({ slug: 'interview-report', type: 'experience' });
  add({
    slug: 'company-question',
    type: 'interview_question',
    company_slug: 'facebook',
    company_name: 'Facebook',
    extra: '{"math":true}',
    updated_at: '2026-10-02',
  });
  db.close();
  process.env.CONTENT_DATABASE_PATH = path;
  const first = publicLibraryList({ page: 1 })!;
  const second = publicLibraryList({ page: 2 })!;
  assert.equal(first.total, 27);
  assert.equal(first.pages, 2);
  assert.equal(first.items.length, 24);
  assert.equal(second.items.length, 3);
  assert.equal(
    new Set([...first.items, ...second.items].map((item) => item.slug)).size,
    27,
  );
  assert.equal(publicLibraryList({ page: 3 }), null);
  assert.deepEqual(Object.keys(PUBLIC_LIBRARY_TYPES).sort(), ['coding_question', 'experience', 'interview_question']);
  assert.equal(publicLibraryList({ type: 'coding_question', page: 1 })!.total, 25);
  for (const slug of [
    'hidden',
    'partial',
    'duplicate',
    '../unsafe',
    'missing',
    "' OR 1=1--",
  ])
    assert.equal(publicLibraryItem('coding_question', slug), null);
  assert.equal(publicLibraryItem('course', 'paid-course'), null);
  for (const type of removed) {
    assert.equal(isPublicLibraryType(type), false);
    assert.equal(publicLibraryItem(type, 'previously-listed'), null);
    // @ts-expect-error Previously valid filters must also fail when passed directly at runtime.
    assert.equal(publicLibraryList({ type, page: 1 }), null);
  }
  assert.equal(publicLibraryList({ type: 'experience', page: 1 })!.total, 1);
  assert.equal(
    publicLibraryItem('coding_question', 'lesson-00')!.body,
    'Search a **sorted** array.',
  );
  assert.equal(
    publicLibraryItem('interview_question', 'company-question')!.math,
    true,
  );
  const entries = [
    ...publicLibraryEntries(0, 20),
    ...publicLibraryEntries(20, 20),
  ];
  assert.equal(entries.length, 27);
  assert.equal(publicLibraryCount(), 27);
  assert.ok(!entries.some((entry) => removed.includes(entry.type)));
  assert.deepEqual(
    entries.map(({ type, slug }) => publicLibraryPath(type, slug)),
    [...first.items, ...second.items].map(({ type, slug }) => publicLibraryPath(type, slug)),
  );
  assert.equal(entries[0].updatedAt, '2026-10-01');
  assert.equal(entries.at(-1)!.updatedAt, '2026-10-02');
  assert.throws(() => publicLibraryEntries(0, 50001), RangeError);
  assert.throws(() => publicLibraryEntries(-1), RangeError);
  assert.throws(() => publicLibraryEntries(0, 0), RangeError);
  // Hiding an employer hides its library spellings too (facebook under meta).
  process.env.HIDDEN_COMPANIES = ' META ,invalid!';
  assert.equal(
    publicLibraryItem('interview_question', 'company-question'),
    null,
  );
  assert.equal(publicLibraryCount(), 26);
  assert.equal(publicLibraryEntries().length, 26);
  assert.equal(publicLibraryList({ page: 1 })!.total, 26);
  assert.equal(existsSync(process.env.DATABASE_PATH!), false);
});

void test('count cache reuses warm counts and invalidates on library replacement, path, visibility and TTL', () => {
  const path = join(folder, 'cache.sqlite');
  copyFileSync(join(folder, 'content.sqlite'), path);
  process.env.CONTENT_DATABASE_PATH = path;
  delete process.env.HIDDEN_COMPANIES;
  // oxlint-disable-next-line typescript/unbound-method -- The spy calls this method with the original database receiver below.
  const originalPrepare = Database.prototype.prepare;
  let counts = 0;
  const prepare = mock.method(
    Database.prototype,
    'prepare',
    function (this: Database.Database, sql: string) {
      if (sql.includes('COUNT(*)')) counts++;
      return originalPrepare.call(this, sql);
    },
  );
  try {
    assert.equal(publicLibraryCount(), 27);
    assert.equal(publicLibraryCount(), 27);
    assert.equal(counts, 1);
    assert.equal(publicLibraryList({ page: 1 })!.total, 27);
    assert.equal(publicLibraryList({ page: 2 })!.total, 27);
    assert.equal(counts, 1, 'sitemap and public lists share the same inclusion policy');
    publicLibraryList({ type: 'interview_question', page: 1 });
    publicLibraryList({ type: 'interview_question', page: 1 });
    assert.equal(counts, 2);
    const originalNow = Date.now;
    const time = mock.method(Date, 'now', () => originalNow() + 16000);
    // Advancing time proves even an unchanged database gets a bounded freshness window.
    try {
      publicLibraryCount();
      assert.equal(counts, 3);
    } finally {
      time.mock.restore();
    }
    process.env.HIDDEN_COMPANIES = 'meta';
    assert.equal(publicLibraryCount(), 26);
    assert.equal(counts, 4);
    const replacement = join(folder, 'replacement.sqlite');
    copyFileSync(path, replacement);
    const db = new Database(replacement);
    db.prepare('DELETE FROM items WHERE slug=?').run('lesson-00');
    db.close();
    renameSync(replacement, path);
    assert.equal(publicLibraryCount(), 25);
    assert.equal(counts, 5);
    process.env.CONTENT_DATABASE_PATH = join(folder, 'content.sqlite');
    assert.equal(publicLibraryCount(), 26);
    assert.equal(counts, 6);
  } finally {
    prepare.mock.restore();
  }
});

void test('server Markdown preserves non-link notation and exposes only supported links and images', () => {
  const html = renderToStaticMarkup(
    createElement(PublicLibraryMarkdown, {
      body: '[q1,q2](A1,A2)->R [read](/?view=content&type=coding_question&slug=lesson-00) [external](https://example.test/read) [unsafe](javascript:alert) ![diagram](/content-assets/abc.png) ![remote](https://example.test/a.png)',
      math: false,
    }),
  );
  assert.match(html.replace(/<[^>]+>/g, ''), /\[q1,q2\]\(A1,A2\)-&gt;R/);
  assert.doesNotMatch(html, /href="A1,A2"/);
  assert.match(
    html,
    /href="\/\?view=content&amp;type=coding_question&amp;slug=lesson-00"/,
  );
  assert.match(html, /href="https:\/\/example.test\/read"/);
  assert.doesNotMatch(html, /href="javascript:/);
  assert.match(html, /src="\/content-assets\/abc.png"/);
  assert.doesNotMatch(html, /src="https:\/\/example.test\/a.png"/);
  assert.match(html, /\[Image: remote\]/);
});

void test('retired links preserve their visible text without reviving pages in Markdown', () => {
  for (const type of removed) {
    const html = renderToStaticMarkup(
      createElement(PublicLibraryMarkdown, {
        body: `[旧文](/?view=content&type=${type}&slug=old) [原页](/library/${type}/old) [分类](https://cswork.org/en/library?type=${type})`,
        math: false,
      }),
    );
    assert.equal(html.replace(/<[^>]+>/g, ''), '旧文 原页 分类');
    assert.doesNotMatch(html, /href=/);
  }
});

void test('search descriptions are plain text, bounded and fall back to the body', () => {
  assert.equal(
    publicLibraryDescription({
      title: 'Title',
      summary: null,
      body: '## Learn **binary search** with [examples](/library).',
    }),
    'Learn binary search with examples.',
  );
  assert.ok(
    publicLibraryDescription({
      title: 'Title',
      summary: 'a'.repeat(400),
      body: '',
    }).length <= 170,
  );
  assert.equal(
    publicLibraryDescription({ title: 'Title', summary: null, body: '' }),
    'Title',
  );
});
