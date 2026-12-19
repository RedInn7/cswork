'use client';

import { useEffect, useRef, useState } from 'react';
import { ArrowRight, Check, CircleCheck, Keyboard, LockKeyhole, RotateCcw, X } from 'lucide-react';
import { api, type Boot } from '@/lib/types';
import { track } from '@/lib/analytics';
import { useLocale, useT } from '@/lib/i18n';
import { englishMessage } from '@/lib/messages-en';
import { ROUTE_SECTIONS, STOP_NAMES } from '@/lib/route-stops';
import { groupIndex, stopCode, type SpeedrunQuestion } from '@/lib/speedrun';
import { StatementMarkdown } from './statement-markdown';
import type { Navigate } from './learning';
import '@/app/speedrun.css';

// The terminal from the workspace wordmark, mid-stride.
function Runner() {
  return (
    <svg className="sr-runner" viewBox="0 0 166 96" fill="none" aria-hidden>
      <g stroke="currentColor" strokeLinecap="round" strokeLinejoin="round">
        <path d="M30 86h85m8 0h13M8 42h20m-9-9h25m-16-8h8M12 50h6" opacity=".35" strokeWidth="2" />
        <path d="m76 60-14 15-24-7M89 60l20 8 16-13M104 39q10 10 21-10M55 34q-15 0-21 14" strokeWidth="6" />
        <g fill="var(--card)" strokeWidth="2.6">
          <path d="M42 65q-9 3-11 12l-8-2q-6-3 5-18l7-2zM32 57l-8 16M118 57l7 9 9-7 8-1q6-1 4-6-3-6-14-3l-5-3zM123 63l11-8 11-1" />
          <path d="M40 47q-4-6-10-3-6 1-6 7-2 7 6 9 6 2 9-4 6-3 1-9ZM34 51q-5-3-6 1M119 29q-3-4 1-9 2-5 8-4 7-1 8 6 5 7-4 11-8 5-13-4ZM128 24q-1 4 4 4" />
        </g>
        <g transform="rotate(10 80 37)">
          <rect x="50" y="12" width="56" height="49" rx="11" fill="currentColor" strokeWidth="3" />
          <rect x="56" y="8" width="55" height="49" rx="10" fill="#0e9d78" strokeWidth="2.8" />
          <path d="M71 22l11 10-11 10m15 0h12" stroke="white" strokeWidth="4.8" />
        </g>
        <path d="M140 9v8m-4-4h8m4 16h5m-2.5-2.5v5" strokeWidth="2.2" />
      </g>
    </svg>
  );
}

const BEST = 'cswork:speedrun:best';
function readBest() {
  try {
    return Number(localStorage.getItem(BEST)) || 0;
  } catch {
    return 0;
  }
}
function saveBest(score: number) {
  try {
    localStorage.setItem(BEST, String(score));
  } catch {
    /* Private mode: the best score just isn't kept. */
  }
}
/** Plain clicks stay in the app; modified clicks open a tab as usual. */
const inApp = (go: () => void) => (e: React.MouseEvent) => {
  if (e.button || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
  e.preventDefault();
  go();
};

export function Speedrun({ boot, navigate }: { boot: Boot; navigate: Navigate }) {
  const t = useT(),
    en = useLocale() === 'en';
  const [round, setRound] = useState(0);
  const [questions, setQuestions] = useState<SpeedrunQuestion[] | null>(null);
  const [error, setError] = useState('');
  const [picks, setPicks] = useState<string[]>([]);
  const [index, setIndex] = useState(0);
  const [best, setBest] = useState({ score: 0, beaten: false });
  const heading = useRef<HTMLHeadingElement>(null);
  const nextButton = useRef<HTMLButtonElement>(null);

  useEffect(() => {
    let cancelled = false;
    api<{ questions: SpeedrunQuestion[] }>('oj/speedrun')
      .then((r) => {
        if (cancelled) return;
        setQuestions(r.questions);
        setPicks([]);
        setIndex(0);
        setError('');
      })
      .catch((e: Error) => !cancelled && setError(e.message));
    return () => {
      cancelled = true;
    };
  }, [round]);

  const q = questions?.[index];
  const picked = picks[index];
  const done = !!questions?.length && index >= questions.length;
  const score = questions ? picks.filter((p, i) => p === questions[i]?.answer).length : 0;

  // A new question or the results take focus, except on the first load of the view.
  useEffect(() => {
    if (questions && (index > 0 || round > 0)) heading.current?.focus();
  }, [questions, index, round]);
  useEffect(() => {
    if (picked) nextButton.current?.focus();
  }, [picked]);

  function answer(slug: string) {
    if (!q || picked) return;
    setPicks((list) => (list.length === index ? [...list, slug] : list));
  }
  function next() {
    if (!questions || !picked) return;
    if (index + 1 === questions.length) {
      const final = picks.filter((p, i) => p === questions[i].answer).length;
      track('speedrun_finish', { score: final });
      const previous = readBest();
      if (final > previous) saveBest(final);
      setBest({ score: Math.max(previous, final), beaten: final > previous && previous > 0 });
    }
    setIndex(index + 1);
  }

  // 1-4 answer, Enter moves on. Buttons and fields keep their own keys.
  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      if (e.defaultPrevented || e.altKey || e.ctrlKey || e.metaKey) return;
      const target = e.target as HTMLElement | null;
      if (target?.closest?.(
        'input, textarea, select, [contenteditable="true"], [role="dialog"], .analytics-panel',
      )) return;
      if (/^[1-4]$/.test(e.key) && q && !picked) {
        e.preventDefault();
        answer(q.choices[Number(e.key) - 1]);
      } else if (e.key === 'Enter' && picked && !target?.closest?.('button, a')) {
        e.preventDefault();
        next();
      }
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  });

  const stopName = (slug: string) =>
    Object.hasOwn(STOP_NAMES, slug) ? STOP_NAMES[slug][en ? 1 : 0] : slug;
  const groupName = (slug: string) => {
    const g = ROUTE_SECTIONS[groupIndex(slug)];
    return g ? (en ? g.en : g.zh) : t('其他', 'Other');
  };
  const title = (item: SpeedrunQuestion) =>
    (en ? item.titleEn || item.titleZh : item.titleZh || item.titleEn) || `#${item.number}`;
  const solveHref = (item: SpeedrunQuestion) => `/?view=problem&problem=${encodeURIComponent(item.id)}`;
  const solve = (item: SpeedrunQuestion) => inApp(() => navigate('problem', { problem: item.id }));
  const again = () => {
    setError('');
    setQuestions(null);
    setRound((n) => n + 1);
  };

  const board = (children: React.ReactNode) => (
    <section className="sr sr-drill" aria-labelledby="sr-heading" lang={en ? 'en' : 'zh'}>
      {children}
    </section>
  );

  if (error)
    return board(
      <div className="sr-board sr-state" role="alert">
        <h2 id="sr-heading">{t('题型快练暂时无法加载', "Couldn't load the speedrun")}</h2>
        <p>{t(error, englishMessage(error))}</p>
        <button type="button" className="sr-cta" onClick={again}>
          <RotateCcw size={15} aria-hidden />
          {t('重试', 'Retry')}
        </button>
      </div>,
    );
  if (!questions)
    return board(
      <output className="sr-board sr-state" aria-busy="true">
        <span id="sr-heading">{t('正在加载题目…', 'Loading questions…')}</span>
      </output>,
    );
  if (!questions.length)
    return board(
      <div className="sr-board sr-state">
        <h2 id="sr-heading">{t('还没有可练的题', 'No problems to drill yet')}</h2>
        <p>{t('暂时没有可用的题目，请稍后再试。', 'Please check back later.')}</p>
      </div>,
    );

  if (done) {
    const groups = new Map<number, { right: number; total: number }>();
    questions.forEach((item, i) => {
      const g = groupIndex(item.answer);
      const entry = groups.get(g) ?? { right: 0, total: 0 };
      entry.total++;
      if (picks[i] === item.answer) entry.right++;
      groups.set(g, entry);
    });
    return board(
      <>
        <div className="sr-board sr-result">
          <Runner />
          <p className="sr-kicker">
            {t('本轮答对', 'Correct answers')}
          </p>
          <h2 id="sr-heading" ref={heading} tabIndex={-1} className="sr-score">
            <span className="sr-led">{score}</span>
            <span className="sr-score-of">/ {questions.length}</span>
            <span className="sr-only">{t('题答对', 'correct')}</span>
          </h2>
          <p className="sr-best">
            {best.beaten && <span className="sr-chip">{t('新纪录', 'New best')}</span>}
            {t(`最佳 ${best.score} / ${questions.length}`, `Best ${best.score} / ${questions.length}`)}
          </p>
          <div className="sr-actions">
            <button type="button" className="sr-cta" onClick={again}>
              <RotateCcw size={15} aria-hidden />
              {t('再来一轮', 'Another round')}
            </button>
            <button type="button" className="sr-link" onClick={() => navigate('problems')}>
              {t('返回题库', 'Problem bank')}
            </button>
            {/* The standalone placement test starts a separate session outside the workspace. */}
            {/* oxlint-disable-next-line next/no-html-link-for-pages */}
            <a className="sr-link" href="/placement">
              {t('做定位测验', 'Take the placement quiz')}
            </a>
          </div>
        </div>
        <div className="sr-paper">
          <h3 className="sr-subhead">{t('各专题答对题数', 'Correct by topic')}</h3>
          <ul className="sr-groups">
            {[...groups].sort(([a], [b]) => a - b).map(([g, { right, total }]) => (
              <li key={g} style={{ '--frac': right / total } as React.CSSProperties}>
                <span>{ROUTE_SECTIONS[g] ? (en ? ROUTE_SECTIONS[g].en : ROUTE_SECTIONS[g].zh) : t('其他', 'Other')}</span>
                <i aria-hidden />
                <b>
                  {right}/{total}
                </b>
              </li>
            ))}
          </ul>
          <h3 className="sr-subhead">{t('逐题回顾', 'Review')}</h3>
          <ol className="sr-review">
            {questions.map((item, i) => {
              const right = picks[i] === item.answer;
              return (
                <li key={item.id} data-right={right || undefined}>
                  {right ? <Check size={15} aria-label={t('答对', 'Correct')} /> : <X size={15} aria-label={t('答错', 'Wrong')} />}
                  <a href={solveHref(item)} onClick={solve(item)}>
                    <span className="sr-num">#{item.number}</span> {title(item)}
                  </a>
                  <span className="sr-review-stop">
                    {stopCode(item.answer)} {stopName(item.answer)}
                  </span>
                </li>
              );
            })}
          </ol>
        </div>
      </>,
    );
  }

  const current = q!;
  // The site language's excerpt, else the other one.
  const excerptEn = en ? !!current.excerptEn : !current.excerptZh;
  const excerpt = excerptEn ? current.excerptEn : current.excerptZh;
  const right = picked === current.answer;
  return board(
    <>
      <div className="sr-progress">
        <p className="sr-count">
          <span className="sr-only">
            {t(`第 ${index + 1} 题，共 ${questions.length} 题`, `Question ${index + 1} of ${questions.length}`)}
          </span>
          <span aria-hidden>
            <b>{index + 1}</b> / {questions.length}
          </span>
        </p>
        <ol className="sr-pips" aria-hidden>
          {questions.map((item, i) => (
            <li
              key={item.id}
              data-state={
                i < picks.length ? (picks[i] === item.answer ? 'right' : 'wrong') : i === index ? 'now' : undefined
              }
            />
          ))}
        </ol>
        <span className="sr-tally">
          <CircleCheck size={16} aria-hidden />
          {t(`答对 ${score} 题`, `${score} correct`)}
        </span>
      </div>
      <div className="sr-sheet">
        <div className="sr-question">
          <h2 id="sr-heading" ref={heading} tabIndex={-1} className="sr-title">
            <span className="sr-num">LeetCode #{current.number}</span>
            {title(current)}
          </h2>
          <Runner />
        </div>
        {excerpt && (
          <div className="sr-excerpt" lang={excerptEn ? 'en' : 'zh'}>
            <StatementMarkdown body={excerpt} />
          </div>
        )}
        <fieldset className="sr-ask">
          <legend className="sr-ask-label">
            {t('这道题主要考什么？', 'Which pattern fits this problem?')}
          </legend>
          <div className="sr-choices">
            {current.choices.map((slug, i) => {
              const state = !picked ? undefined : slug === current.answer ? 'right' : slug === picked ? 'wrong' : 'off';
              return (
                <button
                  key={slug}
                  type="button"
                  className="sr-choice"
                  data-state={state}
                  disabled={!!picked}
                  aria-keyshortcuts={String(i + 1)}
                  onClick={() => answer(slug)}
                >
                  <kbd aria-hidden>{i + 1}</kbd>
                  <span className="sr-choice-name">
                    {stopName(slug)}
                    {picked && (
                      <small>{stopCode(slug)} · {groupName(slug)}</small>
                    )}
                  </span>
                  {state === 'right' && <Check size={19} aria-hidden />}
                  {state === 'wrong' && <X size={19} aria-hidden />}
                  {state === 'right' && <span className="sr-only">{t('（正确答案）', '(correct answer)')}</span>}
                  {state === 'wrong' && <span className="sr-only">{t('（你的选择）', '(your pick)')}</span>}
                </button>
              );
            })}
          </div>
        </fieldset>
        {!picked && (
          <div className="sr-tips">
            {!excerpt && !boot.person && (
              <span className="sr-guest">
                <LockKeyhole size={14} aria-hidden />
                {t('登录后可查看题干', 'Sign in to see the problem excerpt')}
              </span>
            )}
            <span className="sr-hint" aria-hidden>
              <Keyboard size={16} aria-hidden />
              {t('按 1–4 选择答案', 'Press 1–4 to answer')}
            </span>
          </div>
        )}
        <div className="sr-verdict" aria-live="polite">
          {picked && (
            <div data-right={right || undefined}>
              <p className="sr-verdict-head">
                <Check size={16} aria-hidden />
                {right
                  ? t('答对了', 'Correct')
                  : t(
                      `正确答案是「${stopName(current.answer)}」`,
                      `Correct answer: ${stopName(current.answer)}`,
                    )}
              </p>
              <p className="sr-reason">{en ? current.reasonEn || current.reason : current.reason || current.reasonEn}</p>
              <div className="sr-actions">
                <button type="button" ref={nextButton} className="sr-cta" onClick={next}>
                  {index + 1 === questions.length ? t('看成绩', 'See results') : t('下一题', 'Next')}
                  <ArrowRight size={15} aria-hidden />
                  <kbd aria-hidden>Enter</kbd>
                </button>
                <a className="sr-link" href={solveHref(current)} onClick={solve(current)}>
                  {t('去做这题', 'Solve it')}
                </a>
              </div>
            </div>
          )}
        </div>
      </div>
    </>,
  );
}
