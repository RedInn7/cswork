import { existsSync, readFileSync, statSync } from 'node:fs';
import { resolve } from 'node:path';
import { z } from 'zod';
import {
  canonicalCompany,
  companyAliases,
  OTHER_COMPANY,
  oaCompanyName,
  oaCompanyPath,
  oaProblemPath,
} from '@/lib/oa-company-brands';
import { contentLanguage, forReader, type ContentLanguage } from '@/lib/language';
import { TOPIC_NAMES } from '@/lib/route-stops';
import type { SitemapEntry } from '@/lib/seo';
import { scoreReview, type Drill, type DrillReview } from '@/lib/oa-drills';
import type { Person } from './auth';
import { hiddenCompanies } from './env';
import { HttpError, json, limit, limitReader, requirePerson } from './http';
import { problemMarks, readJson } from './my-practice';
import { recordAid } from './practice-aids';
import { judgeProgress } from './practice-progress';
import {
  oaExtraPrograms,
  oaGuide,
  oaJudgeRegistry,
  oaReadyProblems,
  oaVerifiedStatement,
} from './oa-judge';
import { oaExplanationLocal, oaWrittenEditorial } from './oa-written-editorials';
import { oaDifficulty, oaDifficultySlot, oaTopic, type OaTopic } from './oa-topics';

const slug = z
  .string()
  .regex(/^[a-z0-9]+(?:-[a-z0-9]+)*$/)
  .max(160);
const schema = z.object({
  schemaVersion: z.literal(1),
  source: z.object({
    repository: z.literal('https://github.com/RedInn7/OA-Master'),
    commit: z.string().regex(/^[a-f0-9]{40}$/),
    origin: z.literal('https://oamaster.com'),
  }),
  companies: z
    .array(
      z.object({
        slug,
        name: z.string().min(1),
        count: z.number().int().nonnegative(),
      }),
    )
    .max(1000),
  items: z
    .array(
      z.object({
        id: z
          .string()
          .regex(/^oa-[a-z0-9-]+$/)
          .max(200),
        companySlug: slug,
        companyName: z.string().min(1),
        number: z.number().int().positive(),
        title: z.string().min(1).max(2000),
        sourceUrl: z.string().url(),
        languages: z.array(z.string().regex(/^[a-z0-9+#-]+$/)),
        statement: z.string(),
        explanation: z.string(),
        solutions: z.array(
          z.object({
            language: z.string().regex(/^[a-z0-9+#-]+$/),
            code: z.string(),
          }),
        ),
        contentHash: z.string().regex(/^[a-f0-9]{64}$/),
      }),
    )
    .max(20000),
});
type Item = z.infer<typeof schema>['items'][number];
// These source-bound stages are included in #17's four-part exercise.
// A related exercise is not evidence that the source stage is independently judged.
const stripeStageHashes: Readonly<Record<string, string>> = {
  'oa-stripe-14':
    '855dfabe02ab9c9b98fbfb73cb7b58c86263ea916321ef358c32b5d619b88d29',
  'oa-stripe-15':
    '95cc4e5aa33812323df61f1f3cda5a388c74879ba14b2e47ced3675b0fe9584e',
  'oa-stripe-16':
    '1894d8ab716b9b5bd294c0af79cd87646297de9be5c6ab733a070ec129cb8d79',
};
const stripeCombinedHash =
  '8edcfc526cb4ae5bdd1fd560c5f28fd90879d1108530ddb7f2b1e18a08d6f585';
type Company = { slug: string; name: string };
type TopicOf = (id: string) => OaTopic | undefined;
function summary(
  item: Item,
  company: Company,
  ready: ReadonlySet<string>,
  topicOf: TopicOf,
) {
  const topic = topicOf(item.id);
  // Explicit projection: titles/languages only, never statements or reference code.
  return {
    id: item.id,
    companySlug: company.slug,
    companyName: company.name,
    number: item.number,
    title: item.title,
    sourceUrl: item.sourceUrl,
    languages: item.languages,
    judgeStatus: ready.has(item.id)
      ? ('ready' as const)
      : ('reading_only' as const),
    ...(ready.has(item.id) ? { judgeProblemId: item.id } : {}),
    // AI-estimated topics, most important first; non-coding questions say what they are.
    topics: topic?.t ?? [],
    ...(topic && topic.k !== 'coding' && { kind: topic.k }),
  };
}

export function createOaLibrary(
  input: unknown,
  options: {
    solution?: (
      id: string,
      sourceContentHash: string,
    ) => {
      explanation: string;
      /** The editorial in English, from the problem's guide. */
      explanationEn?: string;
      /** The editorial in ja/ko/vi, where the written editorial is translated. */
      explanationLocal?: Partial<Record<ContentLanguage, string>>;
      solutions: { language: string; code: string }[];
    };
    /** Topic estimates per problem; lib/content/oa-topics.json by default. */
    topics?: TopicOf;
  } = {},
) {
  const catalog = schema.parse(input);
  const topicOf = options.topics ?? oaTopic;
  const companies = new Map(
    catalog.companies.map((company) => [company.slug, company]),
  );
  const items = new Map<string, Item>();
  const counts = new Map<string, number>();
  if (companies.size !== catalog.companies.length)
    throw new Error('Duplicate OA company');
  for (const item of catalog.items) {
    const company = companies.get(item.companySlug);
    const url = new URL(item.sourceUrl);
    if (
      !company ||
      company.name !== item.companyName ||
      items.has(item.id) ||
      !item.id.startsWith(`oa-${item.companySlug}-`) ||
      url.origin !== catalog.source.origin ||
      url.username ||
      url.password ||
      url.search ||
      url.pathname !== `/docs/companies/${item.companySlug}`
    )
      throw new Error('Invalid OA catalog identity or source');
    items.set(item.id, item);
    counts.set(item.companySlug, (counts.get(item.companySlug) || 0) + 1);
  }
  for (const company of companies.values())
    if (company.count !== (counts.get(company.slug) || 0))
      throw new Error('OA company count mismatch');
  // One entry per employer: aliased slugs fold into their company; Other is listed last.
  const merged = catalog.companies
    .filter((company) => !Object.hasOwn(companyAliases, company.slug))
    .map(({ slug, name }) => ({ slug, name }))
    .sort(
      (a, b) =>
        Number(a.slug === OTHER_COMPANY) - Number(b.slug === OTHER_COMPANY),
    );
  const employers = new Map(merged.map((company) => [company.slug, company]));
  for (const slug of companies.keys())
    if (!employers.has(canonicalCompany(slug)))
      throw new Error('OA company alias target missing');
  const employer = (item: Item) =>
    employers.get(canonicalCompany(item.companySlug))!;
  /** Visible items and their companies, counted from the items so hidden aliases drop out too. */
  function visible(ready: ReadonlySet<string> = new Set()) {
    const hidden = hiddenCompanies();
    const shown = catalog.items.filter((item) => !hidden.has(item.companySlug));
    const tally = new Map<string, { count: number; ready: number }>();
    for (const item of shown) {
      const slug = employer(item).slug;
      const entry = tally.get(slug) ?? { count: 0, ready: 0 };
      entry.count++;
      if (ready.has(item.id)) entry.ready++;
      tally.set(slug, entry);
    }
    return {
      items: shown,
      companies: merged.flatMap((company) =>
        tally.has(company.slug) ? [{ ...company, ...tally.get(company.slug)! }] : [],
      ),
    };
  }
  function problem(id: string) {
    const item = items.get(id);
    return item && !hiddenCompanies().has(item.companySlug)
      ? { item, company: employer(item) }
      : undefined;
  }
  function find(id: string) {
    const found = problem(id);
    if (!found) throw new HttpError(404, 'OA 题目不存在');
    return found.item;
  }
  return {
    problem,
    /** Compact, public index for the separate problem browser. No source or solution fields. */
    catalog(problems: ReadonlyMap<string, { difficulty?: string; tags: string[] }>) {
      return visible().items.map((item) => {
        const meta = problems.get(item.id);
        const companyName = employer(item).name;
        const tags = meta
          ? meta.tags.filter((tag) => tag !== 'OA' && tag !== companyName)
          : (topicOf(item.id)?.t ?? []).map((slug) => TOPIC_NAMES[slug]?.[0] ?? slug);
        return {
          id: item.id,
          title: item.title,
          companyName,
          tags: tags.slice(0, 3),
          judgeStatus: meta ? 'ready' : 'reading_only',
          difficulty: oaDifficulty(item.id, meta?.difficulty).difficulty ?? null,
        };
      });
    },
    /** Server-rendered company page: the employer and its visible problems in catalog order. */
    company(slug: string, ready: ReadonlySet<string> = new Set()) {
      const shown = visible(ready);
      const company = shown.companies.find((c) => c.slug === slug);
      return company
        ? {
            company,
            items: shown.items
              .filter((item) => employer(item).slug === slug)
              .map((item) => summary(item, company, ready, topicOf)),
          }
        : undefined;
    },
    companies: (ready: ReadonlySet<string> = new Set()) =>
      visible(ready).companies,
    /** /oa, company and problem pages; lastmod is the live judge version's publish time. */
    sitemapEntries(
      ready: ReadonlyMap<string, { updatedAt?: number }> = new Map(),
      /** A ja/ko/vi sitemap: only the problem pages translated into that language. */
      translated?: (id: string) => boolean,
    ): SitemapEntry[] {
      const shown = visible();
      const latest = new Map<string, number>();
      for (const item of shown.items) {
        const at = ready.get(item.id)?.updatedAt || 0;
        const slug = employer(item).slug;
        if (at > (latest.get(slug) || 0)) latest.set(slug, at);
      }
      const date = (at = 0) => (at > 0 ? new Date(at).toISOString() : null);
      // Title-only pages (no statement, nothing to judge) are noindex and stay out.
      const problems = shown.items
        .filter((item) => (ready.has(item.id) || item.statement.trim()) && (!translated || translated(item.id)))
        .map((item) => ({
          path: oaProblemPath(item.companySlug, item.id),
          updatedAt: date(ready.get(item.id)?.updatedAt),
        }));
      if (translated) return problems;
      return [
        { path: '/oa', updatedAt: date(Math.max(0, ...latest.values())) },
        ...shown.companies.map((company) => ({
          path: oaCompanyPath(company.slug),
          updatedAt: date(latest.get(company.slug)),
        })),
        ...problems,
      ];
    },
    list(
      params: URLSearchParams,
      ready: ReadonlySet<string> = new Set(),
      {
        progress = new Map(),
        addedAt = new Map(),
        now = Date.now(),
        random = Math.random,
        difficultyOf = (id: string) => oaDifficultySlot(id),
      }: {
        /** The visitor's judge submissions per problem. */
        progress?: ReadonlyMap<string, 'solved' | 'attempted'>;
        /** When each judgeable problem went online (ms): ?sort=new and newThisWeek. */
        addedAt?: ReadonlyMap<string, number>;
        now?: number;
        random?: () => number;
        /** The level each problem shows (a package's, else the AI estimate): ?difficulty=. */
        difficultyOf?: (id: string) => string | undefined;
      } = {},
    ) {
      const query = (params.get('q') || '')
        .trim()
        .slice(0, 180)
        .toLocaleLowerCase();
      // Old links may still name a merged slug (?company=barclay).
      const company = canonicalCompany((params.get('company') || '').slice(0, 160));
      const shown = visible(ready);
      if (company && !shown.companies.some((c) => c.slug === company))
        throw new HttpError(400, '未知公司');
      const value = params.get('page') || '1';
      const page = /^\d+$/.test(value)
        ? Math.min(10000, Math.max(1, Number(value)))
        : 1;
      // An unknown topic (an old or mistyped link) filters nothing.
      const topicParam = params.get('topic') || '';
      const topic = Object.hasOwn(TOPIC_NAMES, topicParam) ? topicParam : '';
      // todo = not solved yet (as on Line 500); unknown values filter nothing.
      const status = ['solved', 'attempted', 'todo'].find((s) => s === params.get('status'));
      // easy / medium / hard, estimates included; unknown values filter nothing. Only judgeable
      // problems show a level (the rest read "statement only"), so only they match one.
      const difficulty = ['easy', 'medium', 'hard'].find((d) => d === params.get('difficulty'));
      const matched = shown.items.filter(
        (item) =>
          (params.get('ready') !== '1' || ready.has(item.id)) &&
          (!status ||
            (status === 'todo'
              ? progress.get(item.id) !== 'solved'
              : progress.get(item.id) === status)) &&
          (!company || employer(item).slug === company) &&
          (!difficulty || (ready.has(item.id) && difficultyOf(item.id) === difficulty)) &&
          (!query ||
            // Other is also found by the name the UI shows for it.
            `${item.id} ${item.title} ${item.companyName} ${item.number}${employer(item).slug === OTHER_COMPANY ? ` ${oaCompanyName(OTHER_COMPANY, '', 'zh')} other` : ''}`
              .toLocaleLowerCase()
              .includes(query)),
      );
      // Topic counts follow every other filter, so each option says what picking it shows.
      const counts = new Map<string, number>();
      for (const item of matched)
        for (const slug of topicOf(item.id)?.t ?? [])
          counts.set(slug, (counts.get(slug) ?? 0) + 1);
      const found = topic
        ? matched.filter((item) => topicOf(item.id)?.t.includes(topic))
        : matched;
      // Newest first; problems not judgeable yet have no publish time and keep catalog order last.
      if (params.get('sort') === 'new')
        found.sort((a, b) => (addedAt.get(b.id) ?? 0) - (addedAt.get(a.id) ?? 0));
      // "Pick one": an unsolved judgeable problem under these filters.
      const pool =
        params.get('random') === '1'
          ? found.filter((item) => ready.has(item.id) && progress.get(item.id) !== 'solved')
          : [];
      const weekAgo = now - 7 * 24 * 3600 * 1000;
      return {
        items: found.slice((page - 1) * 30, page * 30).map((item) => ({
          ...summary(item, employer(item), ready, topicOf),
          ...(addedAt.has(item.id) && { addedAt: addedAt.get(item.id) }),
        })),
        total: found.length,
        ...(params.get('random') === '1' && {
          random: pool.length ? pool[Math.floor(random() * pool.length)].id : null,
        }),
        // Site-wide, not per filter: the banner that opens ?sort=new.
        newThisWeek: shown.items.filter((item) => ready.has(item.id) && (addedAt.get(item.id) ?? 0) >= weekAgo)
          .length,
        page,
        pageSize: 30,
        // `count` is every listed problem, `ready` the practice-ready ones.
        companies: shown.companies,
        topics: [...counts]
          .map(([slug, count]) => ({ slug, count }))
          .sort((a, b) => b.count - a.count || a.slug.localeCompare(b.slug)),
        source: {
          name: 'OA Master',
          url: catalog.source.origin,
          commit: catalog.source.commit,
        },
      };
    },
    detail(id: string, ready: ReadonlySet<string> = new Set()) {
      const item = find(id);
      const combined = items.get('oa-stripe-17');
      const relatedPractice =
        !ready.has(id) &&
        stripeStageHashes[id] === item.contentHash &&
        combined?.contentHash === stripeCombinedHash &&
        ready.has(combined.id)
          ? {
              problemId: combined.id,
              title: 'Payment Intent 四阶段综合练习',
              description:
                '本阶段包含在四阶段综合练习中；本阶段未单独评测。综合练习使用带时间戳的命令，需实现第 1–4 阶段的全部规则，请按练习页的输入格式提交。',
            }
          : undefined;
      return {
        ...summary(item, employer(item), ready, topicOf),
        statement: item.statement,
        contentHash: item.contentHash,
        ...(relatedPractice ? { relatedPractice } : {}),
      };
    },
    solution(id: string) {
      const item = find(id);
      if (!options.solution)
        throw new HttpError(409, '这道题的题解正在校验，暂未开放');
      return options.solution(id, item.contentHash);
    },
  };
}
let library: ReturnType<typeof createOaLibrary> | undefined;
export function oaLibrary() {
  if (!library) {
    // Private runtime asset, not public/, a client import, or executable MDX.
    const file = resolve('content/oa-master/catalog.json');
    if (statSync(file).size > 64 * 1024 * 1024)
      throw new Error('OA catalog exceeds size budget');
    library = createOaLibrary(JSON.parse(readFileSync(file, 'utf8')), {
      solution: (id, sourceContentHash) => {
        const registry = oaJudgeRegistry();
        const own = oaWrittenEditorial(id);
        const explanationLocal = oaExplanationLocal(own);
        // Not judged here: the written editorial instead of "being checked".
        if (!registry.editorialSha256(id) && own)
          return {
            explanation: own.explanation,
            ...(own.explanationEn ? { explanationEn: own.explanationEn } : {}),
            ...(explanationLocal && { explanationLocal }),
            solutions: own.solutions,
          };
        const solution = registry.solution(id, sourceContentHash);
        // Beside the package, like translations: the guide's English editorial and the verified
        // programs in the languages the registry's one doesn't cover. A judged problem's written
        // editorial is the longer write-up of the same approach; its code stays the registry's.
        const shown = new Set(solution.solutions.map((item) => item.language));
        const explanationEn = own?.explanationEn ?? oaGuide(id)?.explanationEn;
        return {
          ...solution,
          ...(own ? { explanation: own.explanation } : {}),
          ...(explanationEn ? { explanationEn } : {}),
          ...(explanationLocal && { explanationLocal }),
          solutions: [
            ...solution.solutions,
            ...oaExtraPrograms(id).filter((item) => !shown.has(item.language)),
          ],
        };
      },
    });
  }
  return library;
}

type StoredDrill = Drill & Omit<DrillReview, 'hits' | 'missed' | 'falsePositives'>;
let drillFile: Map<string, { packageChecksum: string; drills: StoredDrill[] }> | undefined;
/**
 * Debugging and code-review drills by problem (scripts/oa-judge/build-drills.mjs): a private
 * asset like the registry, since a mutant is the reference solution one to three lines off.
 */
function drillEntries() {
  if (!drillFile) {
    const file = resolve('content/oa-judge/drills.json');
    if (existsSync(file) && statSync(file).size > 64 * 1024 * 1024)
      throw new Error('OA drills exceed size budget');
    drillFile = new Map(
      existsSync(file)
        ? Object.entries((JSON.parse(readFileSync(file, 'utf8')) as { problems: Record<string, { packageChecksum: string; drills: StoredDrill[] }> }).problems)
        : [],
    );
  }
  return drillFile;
}
/** A problem's drills while its company is shown and they were built from its live package; else 404. */
export function currentDrills(id: string) {
  const entry = drillEntries().get(id);
  if (!entry || !oaLibrary().problem(id) || !oaJudgeRegistry().isCurrent(id, entry.packageChecksum))
    throw new HttpError(404, '这道题没有调试练习');
  return entry.drills;
}
/** Drill numbers of every problem that has live drills: the /oa/drills index. */
export function oaDrillIndex() {
  const index = new Map<string, number[]>();
  for (const [id, entry] of drillEntries())
    if (oaLibrary().problem(id) && oaJudgeRegistry().isCurrent(id, entry.packageChecksum))
      index.set(id, entry.drills.map((drill) => drill.n));
  return index;
}
const reviewSchema = z
  .object({ n: z.number().int().nonnegative(), lines: z.array(z.number().int().positive().max(100000)).max(200) })
  .strict();

export async function handleOaLibrary(
  request: Request,
  person: Person | null,
  path: string[],
) {
  // Catalogue and statements are public; solutions and drills stay behind sign-in.
  const [id, action, ...extra] = path;
  // GET drill: the buggy programs; POST review: lines marked on one of them, scored.
  const drill = action === 'drill' || action === 'review';
  if (
    request.method !== (action === 'review' ? 'POST' : 'GET') ||
    extra.length ||
    (action && action !== 'solution' && !drill)
  )
    throw new HttpError(404, 'OA 接口不存在');
  // Deny signed-out solution and drill requests before touching the database or content.
  if (action) requirePerson(person);
  await limitReader(request, person, 'oa-library-read', 120);
  const data = oaLibrary();
  // Reference snippets in the imported source are never returned by the live API.
  if (id && action === 'solution') {
    const solution = data.solution(id);
    // Opening the editorial tab fetches this: before the first AC, the solve counts as assisted.
    recordAid(person!.id, id, 'editorial');
    const { explanationLocal, ...rest } = solution;
    // Only the reader's own language of the ja/ko/vi editorials (X-Language).
    const local = explanationLocal && forReader(explanationLocal, contentLanguage(request.headers.get('x-language')));
    return json({ ...rest, ...(local && Object.keys(local).length && { explanationLocal: local }) });
  }
  // Never the bug's lines or name until a review is submitted.
  if (id && action === 'drill') return json({ items: currentDrills(id).map(({ n, code, budget }) => ({ n, code, budget })) });
  if (id && action === 'review') {
    await limit(person!, 'oa-review-write', 30);
    const d = reviewSchema.parse(await readJson(request, 4000));
    const found = currentDrills(id).find((item) => item.n === d.n);
    if (!found) throw new HttpError(404, '这道题没有调试练习');
    const { bugLines, nameZh, nameEn } = found;
    return json({ ...scoreReview(bugLines, d.lines), bugLines, nameZh, ...(nameEn ? { nameEn } : {}) } satisfies DrillReview);
  }
  const problems = await oaReadyProblems();
  if (!id && new URL(request.url).searchParams.get('catalog') === '1')
    return json({ items: data.catalog(problems) });
  const ready = new Set(problems.keys());
  if (id) {
    const detail = data.detail(id, ready);
    if (ready.has(id)) detail.statement = await oaVerifiedStatement(id);
    return json(detail);
  }
  const progress = person ? judgeProgress(person.id, 'oa-%') : new Map<string, 'solved' | 'attempted'>();
  const page = data.list(new URL(request.url).searchParams, ready, {
    progress,
    addedAt: new Map([...problems].map(([key, meta]) => [key, meta.firstAt])),
    difficultyOf: (id) => oaDifficultySlot(id, problems.get(id)?.difficulty),
  });
  const marks = person ? problemMarks(person.id) : new Map<string, Set<string>>();
  return json({
    ...page,
    // The progress filter only means something with an account.
    signedIn: !!person,
    items: page.items.map((item) => {
      const meta = problems.get(item.id);
      return {
        ...item,
        ...(meta && {
          // The package's default 中等 gives way to the estimate (flagged as such).
          ...oaDifficulty(item.id, meta.difficulty),
          // Company and the generic OA label are already shown in their own column.
          tags: meta.tags
            .filter((tag) => tag !== 'OA' && tag !== item.companyName)
            .slice(0, 3),
        }),
        ...(progress.has(item.id) && { progress: progress.get(item.id) }),
        ...(marks.get(item.id)?.has('star') && { starred: true }),
      };
    }),
  });
}
