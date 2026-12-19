/**
 * Builds the 保研机试 track (by- problems): coding tests from Chinese universities'
 * graduate recommendation exams. Each content/baoyan/<id>/ holds CSWork's own statement
 * (statement.zh.md, statement.en.md), meta.json (where the problem comes from) and
 * problem.py (reference, case generator, common mistakes), run by the book problems'
 * run.py on the local python3. Writes the judge packages and the track's manifest;
 * fails if a mistake survives every hidden case or a package fails the import schema.
 * See scripts/baoyan/README.md.
 *
 *   node --import tsx scripts/baoyan/build.ts            # write both files
 *   node --import tsx scripts/baoyan/build.ts --check    # fail on drift
 *   node --import tsx scripts/baoyan/build.ts <id> ...   # verify these problems only, write nothing
 */
import { spawnSync } from 'node:child_process';
import { existsSync, readFileSync, readdirSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { pathToFileURL } from 'node:url';
import { z } from 'zod';
import { parseStatement } from '../book-problems/build';
import { ojImportSchema, type OjProblemPackage } from '../../lib/oj-types';

export const ROOT = 'content/baoyan';
export const PACKAGES_FILE = `${ROOT}/packages.json`;
export const TRACK_FILE = 'lib/content/baoyan.json';

/** by-<school>-<year|na>-<stage>-<number>, e.g. by-pku-2025-camp-a; a college slug may precede the number (by-pku-2026-camp-ai-a). */
export const BAOYAN_ID = /^by-([a-z]+)-(\d{4}|na)-(camp|pre|sep|na)-([a-z0-9]+(?:-[a-z0-9]+)?)$/;

export const STAGES = {
  camp: { zh: '夏令营', en: 'summer camp' },
  pre: { zh: '预推免', en: 'pre-admission' },
  sep: { zh: '九月推免', en: 'September admission' },
  na: { zh: '', en: '' },
};
const KINDS = {
  official: { zh: '官方原题', en: 'official problem' },
  recalled: { zh: '考生回忆版', en: 'recalled by candidates' },
};

const pair = z.object({ zh: z.string().min(1), en: z.string().min(1) }).strict();
const metaSchema = z
  .object({
    college: pair,
    /** The problem's letter or number in the original exam. */
    label: z.string().min(1).optional(),
    kind: z.enum(['official', 'recalled']),
    /** Where the original is published, e.g. 百练 OJ 公开题. */
    origin: pair.optional(),
    source: z.string().url().optional(),
    /** Seconds and kilobytes, when the defaults (3, 262144) do not fit. */
    timeLimit: z.number().int().min(1).max(10).optional(),
    memoryLimit: z.number().int().optional(),
  })
  .strict();

type Run = {
  level: '简单' | '中等' | '困难';
  tags: string[];
  checker: 'tokens' | 'float-array';
  samples: number;
  inputs: string[];
  expected: string[];
  kills: Record<string, number>;
  slowest: number;
};

export function buildBaoyan(only: string[] = []) {
  const report: string[] = [];
  const schools = z.record(z.string(), pair).parse(JSON.parse(readFileSync(`${ROOT}/schools.json`, 'utf8')));
  const year = (id: string) => BAOYAN_ID.exec(id)?.[2] ?? '';
  const ids = readdirSync(ROOT)
    .filter((name) => existsSync(join(ROOT, name, 'problem.py')) && (!only.length || only.includes(name)))
    // Newest exam first within a school, 'na' years last.
    .sort((a, b) => (year(a) === year(b) ? a.localeCompare(b) : year(a) === 'na' ? 1 : year(b) === 'na' ? -1 : year(b).localeCompare(year(a))));
  const missing = only.filter((id) => !ids.includes(id));
  if (missing.length) throw new Error(`no ${ROOT}/<id>/problem.py for ${missing.join(', ')}`);
  const rows = ids.map((id) => {
    const [, schoolKey, yearText, stageKey] = BAOYAN_ID.exec(id) ?? [];
    if (!schoolKey) throw new Error(`${id}: want by-<school>-<year|na>-<camp|pre|sep|na>-<number>`);
    const school = schools[schoolKey];
    if (!school) throw new Error(`${id}: add "${schoolKey}" to ${ROOT}/schools.json`);
    const folder = join(ROOT, id);
    const meta = metaSchema.safeParse(JSON.parse(readFileSync(join(folder, 'meta.json'), 'utf8')));
    if (!meta.success) throw new Error(`${id}: meta.json ${meta.error.message}`);
    const { college, label, kind, origin, source, timeLimit = 3, memoryLimit = 262144 } = meta.data;
    const stage = STAGES[stageKey as keyof typeof STAGES];
    const result = spawnSync('python3', ['-I', '-S', '-B', 'scripts/book-problems/run.py', folder], {
      encoding: 'utf8',
      maxBuffer: 256 * 1024 * 1024,
      timeout: 300_000,
    });
    if (result.status !== 0) throw new Error(`${id}: ${result.stderr || result.error}`);
    const run = JSON.parse(result.stdout) as Run;
    // ponytail: a local CPU budget for the Python reference, half the default limit; a problem
    // that needs more raises timeLimit in meta.json.
    if (run.slowest > timeLimit / 2) throw new Error(`${id}: the reference takes ${run.slowest}s on one case`);
    report.push(`${id} cases ${run.inputs.length} slowest ${run.slowest}s wrong-killed-on ${Object.values(run.kills).join('/')}`);
    const numbered = yearText === 'na' ? '' : yearText;
    const credit = {
      zh:
        `出处：改编自${school.zh}${numbered && ` ${numbered} 年`}${college.zh}${stage.zh}上机考试${label ? ` ${label} 题` : ''}` +
        `（${KINDS[kind].zh}${origin ? `，${origin.zh}` : ''}）。题面与测试数据由 CSWork 重新编写。${source ? `原题：${source}` : ''}`,
      en:
        `Source: adapted from ${label ? `Problem ${label} of ` : ''}the ${[numbered, school.en, college.en, stage.en].filter(Boolean).join(' ')} coding test` +
        ` (${KINDS[kind].en}${origin ? `, ${origin.en}` : ''}). Statement and tests written by CSWork.${source ? ` Original: ${source}` : ''}`,
    };
    const [zh, en] = (['zh', 'en'] as const).map((locale) => {
      const statement = parseStatement(readFileSync(join(folder, `statement.${locale}.md`), 'utf8'));
      statement.description += `\n\n${credit[locale]}`;
      return statement;
    });
    const payload: OjProblemPackage = {
      schemaVersion: 1,
      problem: {
        id,
        courseId: 'gomall',
        lessonId: '00-overview',
        ...zh,
        difficulty: run.level,
        translations: { en },
        tags: ['保研机试', school.zh, ...run.tags],
        timeLimit,
        memoryLimit,
        outputLimit: 4096,
        checker: run.checker,
        languages: ['python', 'cpp', 'java', 'go'],
      },
      cases: run.inputs.map((input, k) => ({
        name: k < run.samples ? `样例 ${k + 1}` : `测试 ${k + 1 - run.samples}`,
        input,
        expectedOutput: run.expected[k],
        hidden: k >= run.samples,
        weight: 1,
      })),
    };
    const parsed = ojImportSchema.safeParse(payload);
    if (!parsed.success) throw new Error(`${id}: ${parsed.error.message}`);
    const item = {
      id,
      titleZh: zh.title,
      titleEn: en.title,
      difficulty: run.level,
      year: numbered ? Number(numbered) : null,
      stage: stageKey,
      kind,
      // Shown on the row and the public page.
      tagZh: [numbered, college.zh, stage.zh].filter(Boolean).join(' · '),
      tagEn: [numbered, college.en, stage.en && stage.en[0].toUpperCase() + stage.en.slice(1)].filter(Boolean).join(' · '),
    };
    return { schoolKey, payload, item };
  });
  // One group per school, in schools.json order.
  const groups = Object.entries(schools)
    .map(([key, name]) => ({ key, ...name, ids: rows.filter((row) => row.schoolKey === key).map((row) => row.item.id) }))
    .filter((group) => group.ids.length);
  return {
    packages: JSON.stringify(rows.map((row) => row.payload)) + '\n',
    track: JSON.stringify({ groups, problems: groups.flatMap((g) => g.ids.map((id) => rows.find((row) => row.item.id === id)!.item)) }, null, 2) + '\n',
    report,
  };
}

if (import.meta.url === pathToFileURL(process.argv[1] ?? '').href) {
  const args = process.argv.slice(2);
  const only = args.filter((arg) => !arg.startsWith('--'));
  const built = buildBaoyan(only);
  console.log(built.report.join('\n'));
  if (only.length) {
    // Checked, not written: the two files always hold every problem.
  } else if (args.includes('--check')) {
    for (const [file, text] of [[PACKAGES_FILE, built.packages], [TRACK_FILE, built.track]])
      if (readFileSync(file, 'utf8') !== text) {
        console.error(`out of date: ${file}; rerun node --import tsx scripts/baoyan/build.ts`);
        process.exit(1);
      }
  } else {
    writeFileSync(PACKAGES_FILE, built.packages);
    writeFileSync(TRACK_FILE, built.track);
  }
}
