'use client';

import { useEffect, useRef } from 'react';
import { StudyLibrary } from './study-library';
import { OaLibrary } from './oa-library';
import { ClassicList } from './classic-list';
import { SqlTrack } from './sql-track';
import { CoreSkills } from './core-skills';
import { MlCoding } from './ml-coding';
import { classicList, classicLists } from '@/lib/classic-lists';
import type { Navigate } from './learning';
import { useT } from '@/lib/i18n';

/** Problem bank sections: Ling's list, OA problems, the timed mock OA, the SQL, Core Skills and ML Coding tracks and the classic lists. */
export function LibrarySwitch({
  section,
  navigate,
  list = '',
}: {
  section: 'leetcode' | 'oa' | 'mock' | 'sql' | 'core' | 'ml' | 'classic';
  navigate: Navigate;
  /** The classic list shown, when section is 'classic'. */
  list?: string;
}) {
  const t = useT();
  const strip = useRef<HTMLDivElement>(null);
  useEffect(() => {
    const row = strip.current;
    const active = row?.querySelector<HTMLButtonElement>('[aria-pressed="true"]');
    if (!row || !active) return;
    // Keep the selected track in view without scrolling the document on navigation.
    const reveal = () => {
      row.scrollLeft = active.offsetLeft - (row.clientWidth - active.offsetWidth) / 2;
    };
    reveal();
    if (typeof ResizeObserver === 'undefined') return;
    const observer = new ResizeObserver(reveal);
    observer.observe(row);
    observer.observe(active);
    return () => observer.disconnect();
  }, [section, t]);

  const tracks = [
    ['leetcode', t('灵神题单', "Ling's Problem List")],
    ['oa', t('OA 题目', 'OA problems'), 'OA Master'],
    ['mock', t('模拟 OA', 'Mock OA'), t('限时', 'Timed')],
    ['sql', t('SQL 专项', 'SQL track'), 'SQLite'],
    ['core', 'Core Skills', t('手写实现', 'By hand')],
    ['ml', 'ML Coding', 'NumPy'],
  ] as const;
  return (
    <nav className="algorithm-library-switch" aria-label={t('算法题库', 'Problem Bank')}>
      <div ref={strip} className="algorithm-library-tracks">
        {tracks.map(([key, name, hint]) => (
          <button
            key={key}
            type="button"
            title={hint}
            aria-pressed={section === key}
            onClick={() => {
              // Re-navigating would drop the URL filters OaLibrary keeps in sync.
              if (key === 'oa' && section === 'oa') return;
              if (key === 'mock') navigate('mock');
              else if (key === 'leetcode') navigate('problems');
              else navigate('problems', { library: key });
            }}
          >
            {name}
          </button>
        ))}
      </div>
      <label className="algorithm-library-lists" data-active={!!list || undefined}>
        <select
          aria-label={t('经典题单', 'Classic lists')}
          value={list}
          onChange={(event) =>
            event.target.value && navigate('problems', { library: event.target.value })
          }
        >
          <option value="" disabled>
            {t('经典题单', 'Classic lists')}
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
            : list
            ? 'classic'
            : 'leetcode';
  return (
    <div className="algorithm-library">
      <LibrarySwitch section={section} navigate={props.navigate} list={list} />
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
    </div>
  );
}
