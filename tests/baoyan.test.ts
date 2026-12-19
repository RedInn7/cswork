import test, { after, before } from 'node:test';
import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { existsSync, mkdtempSync, readFileSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { resolve } from 'node:path';
import { drizzle } from 'drizzle-orm/better-sqlite3';
import { migrate } from 'drizzle-orm/better-sqlite3/migrator';
import type { Person } from '../lib/server/auth';
import { ojImportSchema, type OjProblemPackage } from '../lib/oj-types';

const dir = mkdtempSync(resolve(tmpdir(), 'cswork-baoyan-'));
process.env.DATABASE_PATH = resolve(dir, 'test.sqlite');
process.env.OJ_ENABLED = 'true';
const { sqlite } = await import('../db/sqlite');
const { buildBaoyan, BAOYAN_ID, PACKAGES_FILE, ROOT, STAGES, TRACK_FILE } = await import('../scripts/baoyan/build');
const { isFreeTrack } = await import('../lib/free-tracks');
const { getJudgeProblem, listPublishedProblems, validateProblemPackage } = await import('../lib/server/oj-problems');

const packages = JSON.parse(readFileSync(PACKAGES_FILE, 'utf8')) as OjProblemPackage[];
const track = JSON.parse(readFileSync(TRACK_FILE, 'utf8')) as {
  groups: { key: string; zh: string; en: string; ids: string[] }[];
  problems: { id: string; titleZh: string; titleEn: string; year: number | null; stage: string; kind: string; tagZh: string; tagEn: string }[];
};
const student: Person = { id: 'student', email: 'student@baoyan.test', name: 'Student', role: 'student', verified: true };
before(() => {
  const db = sqlite();
  migrate(drizzle(db), { migrationsFolder: resolve('drizzle') });
  db.prepare("INSERT INTO courses(id,title,summary,version,published) VALUES('gomall','GoMall','x','1',1)").run();
  db.prepare(
    "INSERT INTO lessons(id,course_id,title,summary,section,position,body,version,updated_at) VALUES('00-overview','gomall','x','x','x',0,'x','1',0)",
  ).run();
  db.prepare(
    "INSERT INTO user(id,name,email,email_verified,created_at,updated_at) VALUES('teacher','Teacher','teacher@baoyan.test',1,0,0)",
  ).run();
});
after(() => rmSync(dir, { recursive: true, force: true }));

test('the build reproduces both files: references rerun and every mistake fails a hidden case', () => {
  const built = buildBaoyan();
  assert.equal(built.packages, readFileSync(PACKAGES_FILE, 'utf8'), 'rerun scripts/baoyan/build.ts');
  assert.equal(built.track, readFileSync(TRACK_FILE, 'utf8'), 'rerun scripts/baoyan/build.ts');
  assert.equal(built.report.length, packages.length);
});

test('ids follow by-<school>-<year>-<stage>-<number> and match the manifest, grouped by school', () => {
  assert.ok(packages.length >= 3);
  const schools = JSON.parse(readFileSync(`${ROOT}/schools.json`, 'utf8')) as Record<string, { zh: string; en: string }>;
  assert.deepEqual(
    track.groups.flatMap((group) => group.ids),
    packages.map((p) => p.problem.id),
  );
  assert.deepEqual(
    track.problems.map((p) => p.id),
    packages.map((p) => p.problem.id),
  );
  for (const group of track.groups) {
    assert.deepEqual({ zh: group.zh, en: group.en }, schools[group.key]);
    for (const id of group.ids) {
      const [, school, year, stage] = BAOYAN_ID.exec(id) ?? [];
      assert.equal(school, group.key, id);
      assert.ok(isFreeTrack(id), id);
      const item = track.problems.find((p) => p.id === id)!;
      assert.deepEqual([item.year, item.stage], [year === 'na' ? null : Number(year), stage], id);
      assert.ok(stage in STAGES && ['official', 'recalled'].includes(item.kind), id);
      assert.ok(item.tagZh && item.tagEn, id);
      for (const file of ['statement.zh.md', 'statement.en.md', 'problem.py', 'meta.json'])
        assert.ok(existsSync(resolve(ROOT, id, file)), `${id}/${file}`);
    }
  }
  for (const id of ['by-pku-2025-camp-a', 'by-thu-na-na-3', 'by-pku-2026-camp-ist-a', 'by-sjtu-2024-pre-12'])
    assert.match(id, BAOYAN_ID);
  for (const id of ['by-PKU-2025-camp-a', 'by-pku-25-camp-a', 'by-pku-2025-summer-a', 'by-pku-2025-camp', 'bk-pku-2025-camp-a'])
    assert.doesNotMatch(id, BAOYAN_ID);
});

test('packages pass the import schema: bilingual with a source line, four languages, samples and hidden cases', () => {
  for (const raw of packages) {
    const { problem, cases } = validateProblemPackage(raw);
    const en = problem.translations!.en!;
    assert.deepEqual(problem.languages, ['python', 'cpp', 'java', 'go'], problem.id);
    assert.ok(['tokens', 'float-array'].includes(problem.checker), problem.id);
    assert.match(problem.description, /\n\n出处：改编自.+上机考试.*（(官方原题|考生回忆版).*）。题面与测试数据由 CSWork 重新编写。/, problem.id);
    assert.match(en.description, /\n\nSource: adapted from .+ coding test \((official problem|recalled by candidates).*\)\. Statement and tests written by CSWork\./, problem.id);
    assert.match(problem.title, /[\u4e00-\u9fff]/, problem.id);
    assert.doesNotMatch(en.title + en.description + en.input + en.output + en.explanation + en.hints.join(''), /[\u4e00-\u9fff]/, problem.id);
    for (const key of ['input', 'output', 'explanation'] as const) assert.ok(problem[key] && en[key], `${problem.id} ${key}`);
    assert.ok(problem.hints.length && en.hints.length === problem.hints.length, problem.id);
    assert.equal(problem.tags[0], '保研机试', problem.id);
    assert.ok(cases.some((c) => !c.hidden) && cases.filter((c) => c.hidden).length >= 3, problem.id);
    assert.ok(cases.every((c) => c.expectedOutput.endsWith('\n') && c.input.endsWith('\n')), problem.id);
  }
  // by- is a free, public track: like core- and bk-, its ids stay in the home lesson.
  const variant = (problem: object) =>
    ojImportSchema.safeParse({ ...packages[0], problem: { ...packages[0].problem, ...problem } }).success;
  assert.equal(variant({}), true);
  assert.equal(variant({ courseId: 'algo-101' }), false);
  assert.equal(variant({ lessonId: 'lesson-2' }), false);
});

test('the release publisher publishes the track once, then skips it; any verified account judges it', async () => {
  const publish = () =>
    spawnSync(process.execPath, ['--import', 'tsx', 'scripts/publish-core-skills.ts', 'teacher@baoyan.test'], {
      env: { ...process.env, ADMIN_EMAILS: 'teacher@baoyan.test' },
      encoding: 'utf8',
      maxBuffer: 64 * 1024 * 1024,
    });
  const first = publish();
  assert.equal(first.status, 0, first.stderr);
  assert.equal(first.stdout.match(/"id":"by-[a-z0-9-]+","status":"published"/g)?.length, packages.length);
  assert.equal(publish().stdout.match(/"id":"by-[a-z0-9-]+","status":"unchanged"/g)?.length, packages.length);
  const listed = (await listPublishedProblems(null)).filter((p) => p.id.startsWith('by-'));
  assert.equal(listed.length, packages.length);
  assert.ok(listed.every((p) => p.freeJudge));
  const snapshot = await getJudgeProblem(student, packages[0].problem.id);
  assert.equal(snapshot.cases.length, packages[0].cases.length);
});
