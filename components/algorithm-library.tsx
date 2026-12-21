'use client';

import { Fragment, useLayoutEffect, useRef } from 'react';
import {
  Building2,
  ChevronDown,
  CodeXml,
  Database,
  GraduationCap,
  ListChecks,
  Network,
  Timer,
} from 'lucide-react';
import { StudyLibrary } from './study-library';
import { OaLibrary } from './oa-library';
import { FeaturedPlans } from './featured-plans';
import { ClassicList } from './classic-list';
import { SqlTrack } from './sql-track';
import { CoreSkills } from './core-skills';
import { MlCoding } from './ml-coding';
import { Baoyan } from './baoyan';
import { classicList, classicLists } from '@/lib/classic-lists';
import type { Navigate } from './learning';
import { useT } from '@/lib/i18n';

function revealTrack(row: HTMLElement, button: HTMLButtonElement) {
  const left = button.offsetLeft;
  const right = left + button.offsetWidth;
  if (left < row.scrollLeft) row.scrollLeft = left;
  else if (right > row.scrollLeft + row.clientWidth) row.scrollLeft = right - row.clientWidth;
}

/** Problem bank sections: Ling's list, OA problems, the timed mock OA, the SQL, Core Skills, ML Coding and 保研机试 tracks and the classic lists. */
export function LibrarySwitch({
  section,
  navigate,
  list = '',
}: {
  section: 'leetcode' | 'oa' | 'mock' | 'sql' | 'core' | 'ml' | 'by' | 'classic';
  navigate: Navigate;
  /** The classic list shown, when section is 'classic'. */
  list?: string;
}) {
  const t = useT();
  const strip = useRef<HTMLDivElement>(null);
  useLayoutEffect(() => {
    const row = strip.current;
    const active = row?.querySelector<HTMLButtonElement>('[aria-pressed="true"]');
    if (!row || !active) return;
    // Keep the selected track in view without scrolling the document on navigation.
    const reveal = () => revealTrack(row, active);
    reveal();
    if (typeof ResizeObserver === 'undefined') return;
    const observer = new ResizeObserver(reveal);
    observer.observe(row);
    observer.observe(active);
    return () => observer.disconnect();
  }, [section, t]);

  const tracks = [
    ['leetcode', ListChecks, t('灵神题单', "Ling's Problem List")],
    ['oa', Building2, t('OA 题目', 'OA problems'), 'OA Master'],
    ['mock', Timer, t('模拟 OA', 'Mock OA'), t('限时', 'Timed')],
    ['sql', Database, t('SQL 专项', 'SQL track'), 'SQLite'],
    ['core', CodeXml, 'Core Skills', t('手写实现', 'By hand')],
    ['ml', Network, 'ML Coding', 'NumPy'],
    ['by', GraduationCap, t('保研机试', 'Grad Exam (CN)'), t('高校真题', 'University exams')],
  ] as const;
  const pickerLabel = t('经典题单', 'Classic lists');
  const selected = classicList(list);
  const listName = selected ? t(selected.nameZh, selected.nameEn) : pickerLabel;
  // Only abbreviate the closed picker. The native menu keeps the full titles.
  const shortNames: Record<string, string> = {
    'leetcode-hot-100': t('热题 100', 'Hot 100'),
    'top-interview-150': t('面试 150', 'Top 150'),
    'leetcode-75': 'LC 75',
    'sword-offer': '剑指 Offer',
    'cracking-the-coding-interview': t('面试金典', 'CtCI'),
  };
  const shortName = shortNames[list] ?? listName;
  return (
    <nav className="algorithm-library-switch" aria-label={t('算法题库', 'Problem Bank')}>
      <div ref={strip} className="algorithm-library-tracks">
        {tracks.map(([key, Icon, name, hint]) => (
          <button
            key={key}
            type="button"
            title={hint}
            aria-pressed={section === key}
            onFocus={({ currentTarget }) => {
              if (strip.current && currentTarget.matches(':focus-visible'))
                revealTrack(strip.current, currentTarget);
            }}
            onClick={() => {
              // Re-navigating would drop the URL filters OaLibrary keeps in sync.
              if (key === section) return;
              if (key === 'mock') navigate('mock');
              else if (key === 'leetcode') navigate('problems');
              else navigate('problems', { library: key });
            }}
          >
            {name}
            <Icon className="algorithm-track-icon" size={16} aria-hidden="true" />
          </button>
        ))}
      </div>
      <label className="algorithm-library-lists" data-active={!!list || undefined}>
        <span className="algorithm-list-caption" aria-hidden="true">
          <span className="algorithm-list-long">
            {selected?.refLabel ? shortName : listName}
          </span>
          <span className="algorithm-list-short">{shortName}</span>
          <ChevronDown className="algorithm-list-caret" size={14} />
        </span>
        <select
          aria-label={pickerLabel}
          title={listName}
          value={list}
          onChange={(event) =>
            event.target.value && navigate('problems', { library: event.target.value })
          }
        >
          <option value="" disabled>
            {pickerLabel}
          </option>
          {classicLists.map((item) => (
            <option key={item.slug} value={item.slug}>
              {t(item.nameZh, item.nameEn)}
            </option>
          ))}
        </select>
      </label>
    </nav>
  );
}

export function AlgorithmLibrary(props: {
  navigate: Navigate;
  availableProblemIds: string[];
  collection?: string;
  visit?: number;
  activity: { problem_id: string; created_at: number }[];
  daily?: import('@/lib/daily-problem').DailyProblem | null;
  purchasedFreezes?: number[];
  signedIn: boolean;
  userId?: string | null;
}) {
  const list = classicList(props.collection)?.slug;
  const section =
    props.collection === 'oa'
      ? 'oa'
      : props.collection === 'sql'
        ? 'sql'
        : props.collection === 'core'
          ? 'core'
          : props.collection === 'ml'
            ? 'ml'
            : props.collection === 'by'
              ? 'by'
            : list
            ? 'classic'
            : 'leetcode';
  return (
    <div className="algorithm-library">
      <FeaturedPlans navigate={props.navigate} />
      <LibrarySwitch section={section} navigate={props.navigate} list={list} />
      <Fragment key={props.visit}>
        {section === 'oa' ? (
          <OaLibrary navigate={props.navigate} />
        ) : section === 'sql' ? (
          <SqlTrack
            navigate={props.navigate}
            availableProblemIds={props.availableProblemIds}
            activity={props.activity}
            signedIn={props.signedIn}
          />
        ) : section === 'core' ? (
          <CoreSkills
            navigate={props.navigate}
            availableProblemIds={props.availableProblemIds}
            activity={props.activity}
            signedIn={props.signedIn}
          />
        ) : section === 'ml' ? (
          <MlCoding
            navigate={props.navigate}
            availableProblemIds={props.availableProblemIds}
            activity={props.activity}
            signedIn={props.signedIn}
          />
        ) : section === 'by' ? (
          <Baoyan
            navigate={props.navigate}
            availableProblemIds={props.availableProblemIds}
            activity={props.activity}
            signedIn={props.signedIn}
          />
        ) : list ? (
          <ClassicList
            key={list}
            slug={list}
            navigate={props.navigate}
            signedIn={props.signedIn}
          />
        ) : (
          <StudyLibrary {...props} />
        )}
      </Fragment>
    </div>
  );
}
