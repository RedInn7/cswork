'use client';

import '@/app/classic-list.css';
import '@/app/collection.css';
import { useEffect, useRef, useState } from 'react';
import {
  ArrowRight,
  Check,
  ChevronDown,
  Circle,
  Clock3,
  ExternalLink,
  Layers,
  ListTree,
  Search,
  Shuffle,
  X,
} from 'lucide-react';
import { Button } from './ui/button';
import { planArt } from './featured-plans';
import { api } from '@/lib/types';
import { useLocale } from '@/lib/i18n';
import { englishMessage } from '@/lib/messages-en';
import { readLcSite, saveLcSite, type LcSite } from '@/lib/lc-site';
import { rememberProblemSequence } from '@/lib/problem-sequence';
import {
  bookProblemUrl,
  classicList,
  leetcodeUrl,
  levelOf,
  problemAppHref,
  problemTitle,
  refLabel,
  sourceUrl,
} from '@/lib/classic-lists';
import type { Navigate } from './learning';

type ClassicItem = {
  /** The LeetCode number; null for a book problem without a main-site twin. */
  number: number | null;
  /** Book lists: the problem's number in the book and its leetcode.cn slug. */
  ref?: string | null;
  refSlug?: string | null;
  slug: string;
  titleZh: string;
  titleEn: string;
  difficulty: string;
  judgeProblemId: string | null;
  external: boolean;
  stop: { slug: string; code: string; nameZh: string; nameEn: string } | null;
  solved: boolean;
  progressStatus: 'solved' | 'attempted' | 'not_started';
  judging: boolean;
  /** Ticked by hand on the list (members; guests keep theirs in this browser). */
  done?: boolean;
};
type Counts = { total: number; ready: number; solved: number };
type ClassicView = {
  collection: Counts & { id: string; mapped?: number };
  groups: (Counts & { nameZh: string; nameEn: string; items: ClassicItem[] })[];
  sequence: string[];
  nextProblemId: string | null;
};

/**
 * A guest's hand ticks on one list: LeetCode numbers in this browser. Book problems
 * without a LeetCode twin have no number and cannot be ticked.
 */
const tickKey = (slug: string) => `cswork:list-done:${slug}`;
function readTicks(slug: string) {
  try {
    const saved: unknown = JSON.parse(
      localStorage.getItem(tickKey(slug)) ?? '[]',
    );
    return Array.isArray(saved)
      ? saved.filter((n): n is number => Number.isInteger(n) && n > 0)
      : [];
  } catch {
    return [];
  }
}
function saveTicks(slug: string, numbers: ReadonlySet<number>) {
  try {
    if (numbers.size)
      localStorage.setItem(tickKey(slug), JSON.stringify([...numbers]));
    else localStorage.removeItem(tickKey(slug));
  } catch {}
}
const flip = (set: ReadonlySet<number>, number: number, on: boolean) => {
  const next = new Set(set);
  if (on) next.add(number);
  else next.delete(number);
  return next;
};

/**
 * A classic list mapped onto the bank: its own groups, a progress bar over problems
 * solved here or ticked by hand, and external rows that open LeetCode. No metro line.
 */
export function ClassicList({
  slug,
  navigate,
  signedIn,
}: {
  slug: string;
  navigate: Navigate;
  signedIn: boolean;
}) {
  const english = useLocale() === 'en';
  const t = (zh: string, en: string) => (english ? en : zh);
  const list = classicList(slug)!;
  const [data, setData] = useState<ClassicView | null>(null);
  const [error, setError] = useState('');
  const [retry, setRetry] = useState(0);
  useEffect(() => {
    let current = true;
    api<ClassicView>(`oj/library?${new URLSearchParams({ collection: slug })}`)
      .then((result) => {
        if (!current) return;
        setData(result);
        setError('');
      })
      .catch((reason: Error) => {
        // A failed background refresh keeps the list already on screen.
        if (current) setError(reason.message);
      });
    return () => {
      current = false;
    };
  }, [slug, retry]);
  // External links open the LeetCode site this browser chose; by default the reader's language's.
  const [site, setSite] = useState<LcSite>(english ? 'com' : 'cn');
  useEffect(() => {
    // oxlint-disable-next-line react/react-compiler -- The saved site exists only in the browser, after hydration.
    setSite(readLcSite(english));
  }, [english]);
  // Hand ticks by LeetCode number: this browser's for guests, user_marks (done) for members.
  const [ticks, setTicks] = useState<ReadonlySet<number>>(new Set());
  const [tickError, setTickError] = useState('');
  useEffect(() => {
    // oxlint-disable-next-line react/react-compiler -- A guest's ticks live only in this browser.
    if (!signedIn) setTicks(new Set(readTicks(slug)));
  }, [slug, signedIn]);
  useEffect(() => {
    if (signedIn && data)
      // oxlint-disable-next-line react/react-compiler -- The account's ticks arrive with the list.
      setTicks(
        new Set(
          data.groups.flatMap((group) =>
            group.items.flatMap((item) =>
              item.done && item.number ? [item.number] : [],
            ),
          ),
        ),
      );
  }, [signedIn, data]);
  // The first signed-in visit moves this browser's ticks into the account, then clears them here.
  const merged = useRef('');
  useEffect(() => {
    if (!signedIn || merged.current === slug) return;
    merged.current = slug;
    const local = readTicks(slug).slice(0, 500);
    if (!local.length) return;
    api('oj/marks', {
      targets: local.map((n) => `problem:lc-${n}`),
      mark: 'done',
    }).then(
      () => {
        saveTicks(slug, new Set());
        setRetry((n) => n + 1);
      },
      // ponytail: a failed merge keeps the ticks here and retries on the next visit.
      () => {},
    );
  }, [signedIn, slug]);
  async function tick(number: number, on: boolean) {
    setTickError('');
    setTicks((current) => flip(current, number, on));
    if (!signedIn) return saveTicks(slug, flip(ticks, number, on));
    try {
      await api('oj/marks', {
        target: `problem:lc-${number}`,
        mark: 'done',
        on,
      });
    } catch (reason) {
      setTicks((current) => flip(current, number, !on));
      setTickError((reason as Error).message);
    }
  }
  useEffect(() => {
    // Solving a problem elsewhere updates the bar when the learner comes back.
    const refresh = () => setRetry((value) => value + 1);
    window.addEventListener('focus', refresh);
    window.addEventListener('cswork:practice-progress-changed', refresh);
    return () => {
      window.removeEventListener('focus', refresh);
      window.removeEventListener('cswork:practice-progress-changed', refresh);
    };
  }, []);

  const open = (event: React.MouseEvent, judgeProblemId: string) => {
    // Let modified clicks open the problem in a new tab.
    if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey)
      return;
    event.preventDefault();
    if (!signedIn) {
      window.dispatchEvent(new Event('cswork:auth-required'));
      return;
    }
    rememberProblemSequence(data?.sequence ?? [judgeProblemId], slug);
    navigate('problem', { problem: judgeProblemId });
  };
  const status = (item: ClassicItem) =>
    item.solved
      ? t('已通过', 'Solved')
      : item.judging
        ? t('判题中', 'Judging')
        : item.progressStatus === 'attempted'
          ? t('未通过', 'Not solved')
          : t('未开始', 'Not started');

  const [query, setQuery] = useState('');
  const [statusFilter, setStatusFilter] = useState('');
  const [difficulty, setDifficulty] = useState('');
  const [topic, setTopic] = useState('');
  const feed = useRef<HTMLDivElement>(null);
  const complete = (item: ClassicItem) =>
    item.solved || (item.number !== null && ticks.has(item.number));

  // Match the server: distinct book exercises can share a LeetCode problem.
  const unique = (items: ClassicItem[]) => [
    ...new Map(
      items.flatMap((item) => {
        const key = item.ref ?? item.number ?? item.judgeProblemId;
        return key ? [[key, item] as const] : [];
      }),
    ).values(),
  ];
  const count = (items: ClassicItem[]) => {
    // A reference-only book exercise with no judge and no tick cannot contribute to progress.
    const rows = unique(items).filter(
      (item) => item.number !== null || item.judgeProblemId,
    );
    const manual = rows.filter((item) => !item.solved && complete(item)).length;
    return { total: rows.length, done: rows.filter(complete).length, manual };
  };
  const items = data?.groups.flatMap((group) => group.items) ?? [];
  const progress = count(items);
  const groupCounts = data?.groups.map((group) => count(group.items)) ?? [];
  const levels = [
    { key: 'easy', value: t('简单', 'Easy') },
    { key: 'medium', value: t('中等', 'Medium') },
    { key: 'hard', value: t('困难', 'Hard') },
    { key: 'unknown', value: t('未分级', 'Unrated') },
  ]
    .map((level) => ({
      ...level,
      ...count(
        items.filter(
          (item) => (levelOf(item.difficulty)?.[0] ?? 'unknown') === level.key,
        ),
      ),
    }))
    .filter(({ total }) => total);
  const term = query.trim().toLowerCase().replace(/^#/, '');
  const visible = (data?.groups ?? [])
    .map((group, index) => ({
      ...group,
      index,
      items: group.items.filter((item) => {
        if (topic && topic !== String(index)) return false;
        if (
          difficulty &&
          difficulty !== (levelOf(item.difficulty)?.[0] ?? 'unknown')
        )
          return false;
        if (statusFilter && complete(item) !== (statusFilter === 'done'))
          return false;
        return (
          !term ||
          [
            item.number,
            item.ref,
            item.titleZh,
            item.titleEn,
            group.nameZh,
            group.nameEn,
          ].some((text) =>
            String(text ?? '')
              .toLowerCase()
              .includes(term),
          )
        );
      }),
    }))
    .filter((group) => group.items.length);
  const filters = !!(term || statusFilter || difficulty || topic);
  const resultCount = filters
    ? unique(visible.flatMap((group) => group.items)).length
    : progress.total;
  const reset = () => {
    setQuery('');
    setStatusFilter('');
    setDifficulty('');
    setTopic('');
  };
  const revealResults = () => {
    if (feed.current && feed.current.getBoundingClientRect().top < 72)
      feed.current.scrollIntoView({ block: 'start' });
  };
  const pickOne = () => {
    const rows =
      feed.current?.querySelectorAll<HTMLAnchorElement>('a.study-row');
    if (!rows?.length) return;
    const row = rows[Math.floor(Math.random() * rows.length)];
    row.focus({ preventScroll: true });
    row.scrollIntoView({ block: 'center' });
  };
  const title = english ? list.nameEn : list.nameZh;
  const topicName = (group: ClassicView['groups'][number]) =>
    english ? group.nameEn : group.nameZh;

  return (
    <section
      className="study-library study-bank classic-list collection"
      lang={english ? 'en' : 'zh'}
    >
      <header className="classic-board" data-plan={planArt(slug)}>
        <div className="collection-kicker">
          {t('经典题单', 'Classic list')}
          {data && (
            <>
              <i aria-hidden />
              {t(
                `${data.groups.length} 个专题`,
                `${data.groups.length} topics`,
              )}
              <i aria-hidden />
              {t(
                `${data.collection.ready} 道可在线判题`,
                `${data.collection.ready} judgeable here`,
              )}
            </>
          )}
        </div>
        <h1>{title}</h1>
        {data && (
          <div className="classic-lead collection-actions">
            {!signedIn ? (
              <Button
                className="route-cta"
                disabled={!visible.length}
                onClick={pickOne}
              >
                <Shuffle size={15} aria-hidden />
                {t('随机一题', 'Pick one')}
              </Button>
            ) : data.nextProblemId ? (
              <Button
                className="route-cta"
                onClick={() => {
                  rememberProblemSequence(data.sequence, slug);
                  navigate('problem', { problem: data.nextProblemId! });
                }}
              >
                {data.collection.solved
                  ? t('开始下一题', 'Start next problem')
                  : t('从第一题开始', 'Start the first problem')}
                <ArrowRight size={16} aria-hidden />
              </Button>
            ) : null}

            <a href={sourceUrl(list)} target="_blank" rel="noopener noreferrer">
              {t('原题单', 'Original list')}{' '}
              <ExternalLink size={14} aria-hidden />
              <span className="sr-only">
                {t('（在新窗口打开）', ' (opens in a new tab)')}
              </span>
            </a>
          </div>
        )}
      </header>
      {data && (
        <aside
          className="collection-summary"
          aria-label={t('题单进度与难度', 'Progress and difficulty')}
        >
          <div className="collection-summary-title">
            <h2>{t('刷题进度', 'Progress')}</h2>
            <div className="classic-count" aria-live="polite">
              <strong>{progress.done}</strong>
              {t(` / ${progress.total} 道已完成`, ` of ${progress.total} done`)}
            </div>
          </div>
          <progress
            className="classic-progress"
            max={progress.total || 1}
            value={progress.done}
            aria-label={t(
              '题单进度：判题通过或手动标记',
              'List progress: solved here or ticked by hand',
            )}
          />
          <div className="collection-matrix">
            <div className="collection-wheel" aria-hidden="true">
              <svg viewBox="0 0 100 100">
                {levels.map((level, i) => {
                  const start = levels
                    .slice(0, i)
                    .reduce((n, entry) => n + entry.total, 0);
                  const size = (100 * level.total) / progress.total;
                  const gap = levels.length > 1 ? Math.min(size / 3, 1.25) : 0;
                  return (
                    <circle
                      key={level.key}
                      data-level={level.key}
                      data-muted={
                        (!!difficulty && difficulty !== level.key) || undefined
                      }
                      cx="50"
                      cy="50"
                      r="42"
                      pathLength="100"
                      fill="none"
                      strokeDasharray={`${size - gap} ${100 - size + gap}`}
                      strokeDashoffset={
                        (-100 * start) / progress.total - gap / 2
                      }
                    />
                  );
                })}
              </svg>
              <strong>{progress.total}</strong>
              <span>{t('总题数', 'Problems')}</span>
            </div>
            <fieldset
              className="collection-levels"
              aria-label={t('按难度筛选', 'Filter by difficulty')}
            >
              {levels.map(({ key, value, total, done }) => (
                <button
                  key={key}
                  type="button"
                  data-level={key}
                  aria-pressed={difficulty === key}
                  onClick={() => {
                    setDifficulty(difficulty === key ? '' : key);
                    revealResults();
                  }}
                >
                  <span>{value}</span>
                  <span>
                    <span className="collection-level-done">{done} / </span>
                    <b>{total}</b>
                  </span>
                </button>
              ))}
            </fieldset>
          </div>
          {progress.manual > 0 && (
            <span className="classic-manual">
              {t(
                `其中 ${progress.manual} 道是手动标记`,
                `${progress.manual} ticked by hand`,
              )}
            </span>
          )}
          <details className="collection-guide">
            <summary>
              {t('题单说明', 'About this list')}{' '}
              <ChevronDown size={15} aria-hidden />
            </summary>
            <p>
              {t(
                'CSWork 按题号整理此题单。本站题目通过判题后自动计入进度，也可以手动勾选。标有「站外」的题目在力扣练习。',
                'CSWork maps this list by problem number. Submissions accepted here count automatically. You can also tick problems manually, including those marked external on LeetCode.',
              )}
            </p>
            {list.refLabel && data.collection.mapped !== undefined && (
              <p className="classic-coverage">
                {t(
                  `${data.collection.mapped} / ${data.collection.total} 道有力扣主站对应题。其余书中题目由 CSWork 重写题面、自编测试数据。`,
                  `${data.collection.mapped} of ${data.collection.total} have a LeetCode twin. CSWork supplies statements and tests for the remaining book problems.`,
                )}
              </p>
            )}
          </details>
        </aside>
      )}
      <div className="collection-feed" ref={feed}>
        {data && (
          <>
            <div className="collection-toolbar">
              <label className="collection-search">
                <Search size={17} aria-hidden />
                <input
                  type="search"
                  value={query}
                  onChange={(event) => setQuery(event.target.value)}
                  aria-label={t('搜索题目', 'Search problems')}
                  placeholder={t(
                    '搜索题号、题目或专题',
                    'Search number, title or topic',
                  )}
                />
              </label>
              <select
                className="collection-topics"
                value={topic}
                aria-label={t('选择专题', 'Choose topic')}
                onChange={(event) => setTopic(event.target.value)}
              >
                <option value="">{t('全部专题', 'All topics')}</option>
                {data.groups.map((group, i) => (
                  <option key={i} value={i}>
                    {topicName(group)}
                  </option>
                ))}
              </select>
              <select
                value={statusFilter}
                aria-label={t('完成状态', 'Completion')}
                onChange={(event) => setStatusFilter(event.target.value)}
              >
                <option value="">{t('全部状态', 'All statuses')}</option>
                <option value="todo">{t('未完成', 'Unfinished')}</option>
                <option value="done">{t('已完成', 'Completed')}</option>
              </select>
              <fieldset className="classic-site">
                <legend className="sr-only">
                  {t(
                    '站外题打开的力扣站点',
                    'LeetCode site for external problems',
                  )}
                </legend>
                {(['cn', 'com'] as const).map((value) => (
                  <button
                    key={value}
                    type="button"
                    aria-label={
                      value === 'cn'
                        ? t('力扣 CN', 'LeetCode CN')
                        : 'LeetCode US'
                    }
                    aria-pressed={site === value}
                    onClick={() => {
                      setSite(value);
                      saveLcSite(value);
                    }}
                  >
                    <span className="collection-site-name">
                      {value === 'cn' ? t('力扣 ', 'LeetCode ') : 'LeetCode '}
                    </span>
                    {value === 'cn' ? 'CN' : 'US'}
                  </button>
                ))}
              </fieldset>
            </div>
            {filters && (
              <div className="collection-results">
                <output>
                  <span>
                    {t(
                      `找到 ${resultCount} 道题`,
                      `${resultCount} ${resultCount === 1 ? 'result' : 'results'}`,
                    )}
                  </span>
                  {difficulty && (
                    <span>
                      {levels.find((level) => level.key === difficulty)?.value}
                    </span>
                  )}
                </output>
                <button type="button" onClick={reset}>
                  <X size={14} aria-hidden />
                  {t('清除筛选', 'Clear filters')}
                </button>
              </div>
            )}
          </>
        )}
        {tickError && (
          <p className="classic-tick-error" role="alert">
            {t(tickError, englishMessage(tickError))}
          </p>
        )}
        {error && !data ? (
          <div className="study-state" role="alert">
            <p>{t(error, englishMessage(error))}</p>
            <Button
              variant="outline"
              onClick={() => {
                setError('');
                setRetry((n) => n + 1);
              }}
            >
              {t('重新加载', 'Reload')}
            </Button>
          </div>
        ) : !data ? (
          <output className="study-state">
            {t('正在加载题单…', 'Loading collection…')}
          </output>
        ) : (
          visible.map((group) => {
            const index = group.index;
            return (
              <section
                key={`${group.nameEn}-${index}`}
                className="classic-group"
                aria-labelledby={`classic-group-${index}`}
              >
                <h2 className="route-heading" id={`classic-group-${index}`}>
                  <Layers size={16} aria-hidden />
                  <span className="route-heading-name">
                    {english ? group.nameEn : group.nameZh}
                  </span>
                  <span className="route-count">
                    {groupCounts[index].done}/{groupCounts[index].total}
                    <meter
                      min={0}
                      max={groupCounts[index].total || 1}
                      value={groupCounts[index].done}
                      aria-hidden="true"
                    />
                  </span>
                </h2>
                <div className="study-list">
                  {group.items.map((item) => {
                    const level = levelOf(item.difficulty);
                    const next =
                      signedIn &&
                      !!item.judgeProblemId &&
                      item.judgeProblemId === data.nextProblemId;
                    const body = (
                      <>
                        <span
                          className="study-progress"
                          data-progress={
                            item.external
                              ? undefined
                              : item.solved
                                ? 'solved'
                                : item.progressStatus
                          }
                          title={item.external ? undefined : status(item)}
                        >
                          {item.external ? (
                            <ExternalLink size={15} aria-hidden="true" />
                          ) : item.solved ? (
                            <Check size={18} aria-hidden="true" />
                          ) : item.judging ? (
                            <Clock3 size={18} aria-hidden="true" />
                          ) : item.progressStatus === 'attempted' ? (
                            <Circle size={18} aria-hidden="true" />
                          ) : null}
                          {!item.external && signedIn && (
                            <span className="sr-only">{status(item)}</span>
                          )}
                        </span>
                        <span className="study-row-main">
                          <strong>
                            {next && (
                              <span className="route-next-pill">
                                {t('下一题', 'Next')}
                              </span>
                            )}
                            <span className="study-number">
                              {item.ref
                                ? refLabel(list, item.ref, english)
                                : `${item.number}.`}
                            </span>{' '}
                            {problemTitle(item, english)}
                          </strong>
                          <span className="classic-tags">
                            {item.ref && item.number !== null && (
                              <span
                                className="classic-twin"
                                title={t(
                                  '力扣主站上的同一道题',
                                  'The same problem on LeetCode',
                                )}
                              >
                                LeetCode {item.number}
                              </span>
                            )}
                            {item.stop && (
                              <span
                                className="classic-stop"
                                title={t(
                                  `500 路第 ${item.stop.code} 站`,
                                  `Line 500, stop ${item.stop.code}`,
                                )}
                              >
                                <span className="route-code">
                                  {item.stop.code}
                                </span>
                                {english ? item.stop.nameEn : item.stop.nameZh}
                              </span>
                            )}
                            {item.external && (
                              <span className="classic-external">
                                {t('站外', 'External')}
                              </span>
                            )}
                          </span>
                        </span>
                        <span className="study-level" data-level={level?.[0]}>
                          {level ? (english ? level[2] : level[1]) : ''}
                        </span>
                      </>
                    );
                    const link = item.judgeProblemId ? (
                      <a
                        className="study-row"
                        href={problemAppHref(item.judgeProblemId)}
                        data-next={next || undefined}
                        onClick={(event) => open(event, item.judgeProblemId!)}
                      >
                        {body}
                      </a>
                    ) : (
                      <a
                        className="study-row"
                        data-external
                        href={
                          // A book problem opens its own page; a LeetCode number its problem.
                          item.refSlug
                            ? bookProblemUrl(item.refSlug)
                            : leetcodeUrl(item.number!, item.slug, site)
                        }
                        target="_blank"
                        rel="noopener noreferrer"
                      >
                        {body}
                        <span className="sr-only">
                          {t('（在新窗口打开）', ' (opens in a new tab)')}
                        </span>
                      </a>
                    );
                    const name = `${item.ref ? refLabel(list, item.ref, english) : `${item.number}.`} ${problemTitle(item, english)}`;
                    // Every row is a tick box and a link, so the zebra stripes stay regular. A book
                    // problem judged here as CSWork's rewrite keeps its leetcode.cn page as a reference.
                    return (
                      <div
                        key={item.ref ?? item.number}
                        className="classic-row"
                        data-complete={complete(item) || undefined}
                      >
                        {item.number ? (
                          <label
                            className="classic-tick"
                            title={t(
                              '做完了就打勾（不经过判题）',
                              'Tick when done (not judged)',
                            )}
                          >
                            <input
                              type="checkbox"
                              checked={ticks.has(item.number)}
                              aria-label={t(`已做：${name}`, `Done: ${name}`)}
                              onChange={(event) =>
                                void tick(item.number!, event.target.checked)
                              }
                            />
                          </label>
                        ) : (
                          <span className="classic-tick" />
                        )}
                        {link}
                        {item.refSlug &&
                          item.number === null &&
                          item.judgeProblemId && (
                            <a
                              className="classic-source"
                              href={bookProblemUrl(item.refSlug)}
                              target="_blank"
                              rel="noopener noreferrer"
                              title={t(
                                '力扣中国站上的原题，仅供参考',
                                'The original on leetcode.cn, for reference',
                              )}
                            >
                              {t('原题', 'Original')}
                              <ExternalLink size={12} aria-hidden="true" />
                              <span className="sr-only">
                                {t(
                                  `：${name}（在新窗口打开）`,
                                  `: ${name} (opens in a new tab)`,
                                )}
                              </span>
                            </a>
                          )}
                      </div>
                    );
                  })}
                </div>
              </section>
            );
          })
        )}
      </div>
      {data && (
        <nav
          className="collection-directory"
          aria-label={t('专题目录', 'Topics')}
        >
          <h2>
            <ListTree size={18} aria-hidden />
            {t('专题目录', 'Topics')}
          </h2>
          <div>
            <button
              type="button"
              aria-pressed={!topic}
              onClick={() => {
                setTopic('');
                revealResults();
              }}
            >
              <span>{t('全部专题', 'All topics')}</span>
              <span>{progress.total}</span>
            </button>
            {data.groups.map((group, i) => (
              <button
                key={i}
                type="button"
                aria-pressed={topic === String(i)}
                onClick={() => {
                  setTopic(topic === String(i) ? '' : String(i));
                  revealResults();
                }}
              >
                <span>{topicName(group)}</span>
                <span>
                  {groupCounts[i].done === groupCounts[i].total &&
                  groupCounts[i].total > 0 ? (
                    <Check size={15} aria-label={t('已完成', 'Completed')} />
                  ) : (
                    groupCounts[i].total
                  )}
                </span>
              </button>
            ))}
          </div>
        </nav>
      )}
    </section>
  );
}
