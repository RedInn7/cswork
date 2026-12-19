/** Exercise rendered production HTML, not just metadata helper return values. */
import assert from 'node:assert/strict';
import { mkdtempSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { dirname, join, resolve } from 'node:path';
import { spawn } from 'node:child_process';
import { setTimeout as delay } from 'node:timers/promises';
import Database from 'better-sqlite3';
import { drizzle } from 'drizzle-orm/better-sqlite3';
import { migrate } from 'drizzle-orm/better-sqlite3/migrator';

const dir = mkdtempSync(join(tmpdir(), 'cswork-seo-http-'));
const entry = resolve('dist/standalone/server.js');
const contentPath = join(dir, 'content.sqlite');
const db = new Database(contentPath);
db.exec(`CREATE TABLE items (
  type TEXT, slug TEXT, title TEXT, summary TEXT, company_slug TEXT, company_name TEXT,
  role TEXT, category TEXT, round TEXT, difficulty TEXT, updated_at TEXT, published_at TEXT, body TEXT, extra TEXT DEFAULT '{}',
  listed INTEGER DEFAULT 1, partial INTEGER DEFAULT 0, dup_of TEXT
);`);
const insert = db.prepare(
  'INSERT INTO items(type,slug,title,summary,body,listed,partial,dup_of) VALUES(?,?,?,?,?,?,?,?)',
);
for (let i = 0; i < 26; i++) {
  insert.run(
    'coding_question',
    `question-${String(i).padStart(2, '0')}`,
    `Question ${i}`,
    'Practice algorithms with worked examples.',
    '## A worked example\n\nUse a hash map to find the answer.\n\nMapping: [q1,q2](A1,A2)->R\n\n```js\nconst seen = new Map();\n```',
    1,
    0,
    null,
  );
}
insert.run(
  'coding_question',
  'unlisted',
  'Unlisted sentinel',
  null,
  'Must not be published.',
  0,
  0,
  null,
);
insert.run(
  'coding_question',
  'partial',
  'Partial sentinel',
  null,
  'Must not be published.',
  1,
  1,
  null,
);
insert.run(
  'coding_question',
  'duplicate',
  'Duplicate sentinel',
  null,
  'Must not be published.',
  1,
  0,
  '{"id":"original"}',
);
insert.run(
  'guide',
  'template-guide',
  'Template company guide',
  'An overview.',
  'A readable guide.',
  1,
  0,
  null,
);
const retired = ['algorithm', 'concept', 'article', 'cheatsheet', 'guide'];
for (const type of retired)
  insert.run(type, 'former', 'Retired sentinel', null, 'Archived resource.', 1, 0, null);
db.close();
// The OA sitemap shard reads published judge versions from the app database.
const appDb = new Database(join(dir, 'app.sqlite'));
migrate(drizzle(appDb), { migrationsFolder: resolve('drizzle') });
appDb.close();
const base = 'http://127.0.0.1:4328';
const server = spawn(process.execPath, [entry], {
  cwd: dirname(entry),
  env: {
    PATH: process.env.PATH,
    NODE_ENV: 'production',
    NODE_OPTIONS: '--max-old-space-size=1024',
    HOST: '127.0.0.1',
    PORT: '4328',
    APP_URL: base,
    DATABASE_PATH: join(dir, 'app.sqlite'),
    CONTENT_DATABASE_PATH: contentPath,
    BETTER_AUTH_SECRET: 'local-seo-test-only-secret-at-least-32-characters',
    OJ_ENABLED: 'false',
  },
  stdio: ['ignore', 'pipe', 'pipe'],
});
let logs = '';
for (const stream of [server.stdout, server.stderr])
  stream.on('data', (chunk) => {
    logs = (logs + chunk).slice(-10000);
  });
try {
  let ready = false;
  for (let i = 0; i < 150; i++) {
    assert.equal(server.exitCode, null, logs);
    try {
      if ((await fetch(base + '/robots.txt')).ok) {
        ready = true;
        break;
      }
    } catch {}
    await delay(200);
  }
  assert(ready, 'Preview did not start: ' + logs);
  // The checks below read the English pages; the site itself defaults to Simplified Chinese.
  async function html(path, expected = 200, headers = { cookie: 'cswork_locale=en' }) {
    const response = await fetch(base + path, { headers });
    assert.equal(response.status, expected, `${path}: ${logs}`);
    return response.text();
  }
  const chineseHome = await html('/', 200, {});
  assert.match(chineseHome, /<html lang="zh-CN"/);
  assert.match(
    chineseHome.replace(/<script\b[^>]*>[\s\S]*?<\/script>/gi, ''),
    /<h1[^>]*>免费刷 LeetCode 题和 OA 真题<\/h1>/,
  );
  const home = await html('/');
  const visibleHome = home.replace(/<script\b[^>]*>[\s\S]*?<\/script>/gi, '');
  assert.match(
    visibleHome,
    /<h1[^>]*>Free LeetCode problems and real OA questions<\/h1>/,
  );
  assert.match(visibleHome, /href="\/library"/);
  assert.match(home, /name="description"[^>]*content="[^"]*online assessment/);
  assert.match(home, /rel="canonical"[^>]*href="https:\/\/cswork.org\/?"/);
  assert.match(home, /property="og:title"/);
  assert.match(home, /name="twitter:card"/);
  assert.match(home, /application\/ld\+json/);
  // Language URLs: the same routes under a prefix, each its own canonical with hreflang to the others.
  const english = await html('/en', 200, {});
  assert.match(english, /<html lang="en"/);
  assert.match(english, /rel="canonical"[^>]*href="https:\/\/cswork.org\/en"/);
  assert.match(english, /hrefLang="zh-Hans"[^>]*href="https:\/\/cswork.org\/?"/i);
  assert.match(english, /hrefLang="ja"[^>]*href="https:\/\/cswork.org\/ja"/i);
  assert.match(english, /hrefLang="x-default"[^>]*href="https:\/\/cswork.org\/en"/i);
  assert.match(await html('/ja', 200, {}), /<html lang="ja"[\s\S]*<title>[^<]*コーディングテスト/);
  assert.match(await html('/zh-Hant', 200, {}), /<html lang="zh-Hant"[\s\S]*<title>[^<]*演算法/);
  assert.match(
    await html('/en/library/coding_question/question-00', 200, {}),
    /rel="canonical"[^>]*href="https:\/\/cswork.org\/en\/library\/coding_question\/question-00"/,
  );
  await html('/en/library/coding_question/missing', 404, {});
  assert.match(await html('/en/sitemap/1'), /<loc>https:\/\/cswork.org\/en\/acm-io<\/loc>/);
  // A first visit follows the browser's language; crawlers and returning readers stay put.
  const visit = (headers) => fetch(base + '/library', { redirect: 'manual', headers: { accept: 'text/html', ...headers } });
  const sent = await visit({ 'accept-language': 'en-US,en;q=0.9' });
  assert.equal(sent.status, 307);
  assert.equal(new URL(sent.headers.get('location'), base).pathname, '/en/library');
  assert.equal((await visit({ 'accept-language': 'en-US,zh-CN;q=0.8' })).status, 200);
  assert.equal((await visit({ 'accept-language': 'en', cookie: 'cswork_locale=zh' })).status, 200);
  assert.equal((await visit({ 'accept-language': 'en', 'user-agent': 'Googlebot/2.1' })).status, 200);
  // 公开入口必须出现在初始页面中，不依赖浏览器执行脚本。
  const initial = english.replace(/<script\b[^>]*>[\s\S]*?<\/script>/gi, '');
  for (const link of ['/en/lists/top-interview-150', '/en/topics/binary-search', '/en/oa']) {
    assert.ok(initial.includes('href="' + link + '"'), link);
    assert.ok(english.includes('https://cswork.org' + link), link);
  }
  assert.ok(english.includes('CollectionPage'));
  assert.match(english, /<title>Free LeetCode/);
  assert.match(chineseHome, /<title>免费刷题网站/);
  assert.match(chineseHome, /"isAccessibleForFree":true/);
  for (const [from, to] of [['/?view=problems', '/'], ['/en?view=speedrun', '/en'],
    ['/?view=resources&type=guide', '/'], ['/en?view=content&type=concept&slug=former', '/en']]) {
    const response = await fetch(base + from, { redirect: 'manual' });
    assert.equal(response.status, 308);
    assert.equal(new URL(response.headers.get('location'), base).href, base + to);
  }
  const filtered = await html('/?view=problems&section=binary-search');
  assert.match(filtered, /name="robots"[^>]*content="[^"]*noindex/);
  assert.doesNotMatch(filtered, /"@type":"CollectionPage"/);
  const workspace = await html('/?view=account');
  assert.match(workspace, /name="robots"[^>]*content="[^"]*noindex/);
  const catalog = await html('/library');
  assert.match(catalog, /href="\/library\/coding_question\/question-00"/);
  assert.match(catalog, /href="\/library\?page=2"/);
  assert.doesNotMatch(catalog, /(?:Unlisted|Partial|Duplicate|Retired) sentinel/);
  const page2 = await html('/library?page=2');
  assert.match(
    page2,
    /rel="canonical"[^>]*href="https:\/\/cswork.org\/library\?page=2"/,
  );
  const article = await html('/library/coding_question/question-00');
  assert.match(article, /<h1[^>]*>Question 0<\/h1>/);
  assert.match(
    article.replace(/<script\b[^>]*>[\s\S]*?<\/script>/gi, ''),
    /Use a hash map to find the answer/,
  );
  assert.match(
    article,
    /rel="canonical"[^>]*href="https:\/\/cswork.org\/library\/coding_question\/question-00"/,
  );
  assert.match(
    article.replace(/<script\b[^>]*>[\s\S]*?<\/script>/gi, ''),
    /\[q1,q2\]\(A1,A2\)/,
  );
  assert.doesNotMatch(article, /href="A1,A2"/);
  for (const type of retired) {
    await html(`/library/${type}/former`, 404);
    await html(`/library?type=${type}`, 404);
    assert.ok(!catalog.includes(`href="/library?type=${type}"`));
  }
  await html('/library/guide/template-guide', 404);
  for (const path of [
    '/library/coding_question/unlisted',
    '/library/coding_question/partial',
    '/library/coding_question/duplicate',
    '/library/coding_question/missing',
    '/library?type=private',
    '/library?view=recent&type=algorithm',
    '/library?page=99999',
  ])
    await html(path, 404);
  const robots = await html('/robots.txt');
  assert.match(robots, /Sitemap: https:\/\/cswork.org\/sitemap.xml/);
  assert.match(robots, /Disallow: \/api\//);
  const sitemap = await html('/sitemap.xml');
  let allMaps = sitemap;
  for (const [, url] of sitemap.matchAll(
    /<loc>(https:\/\/cswork.org\/sitemap\/[^<]+)<\/loc>/g,
  )) {
    allMaps += await html(new URL(url).pathname);
  }
  assert.match(
    allMaps,
    /https:\/\/cswork.org\/library\/coding_question\/question-00/,
  );
  assert.match(allMaps, /https:\/\/cswork.org\/oa\/[a-z0-9-]+\/oa-[a-z0-9-]+</);
  assert.doesNotMatch(
    allMaps,
    /coding_question\/(?:unlisted|partial|duplicate)|library\/(?:guide|article|algorithm|cheatsheet|concept)\/|view=|localhost/,
  );
  // Static pages are listed before the library in the first shard.
  assert.match(allMaps, /<loc>https:\/\/cswork.org\/acm-io<\/loc>/);
  const acmIo = await html('/acm-io');
  assert.match(
    acmIo,
    /rel="canonical"[^>]*href="https:\/\/cswork.org\/acm-io"/,
  );
  assert.match(acmIo, /ACM 模式输入输出模板/);
  assert.match(acmIo, /while \(cin &gt;&gt; a &gt;&gt; b\)/);
  assert.match(acmIo, /"@type":"BreadcrumbList"/);
  const privacy = await html('/privacy');
  assert.match(
    privacy,
    /rel="canonical"[^>]*href="https:\/\/cswork.org\/privacy"/,
  );
  console.log(
    'SEO HTTP checks passed: server-rendered content, metadata, pagination, exclusions, real 404s and sitemaps.',
  );
} finally {
  server.kill('SIGTERM');
  await new Promise((resolveExit) => {
    if (server.exitCode !== null) return resolveExit();
    server.once('exit', resolveExit);
    setTimeout(() => {
      server.kill('SIGKILL');
      resolveExit();
    }, 5000).unref();
  });
  rmSync(dir, { recursive: true, force: true });
}
