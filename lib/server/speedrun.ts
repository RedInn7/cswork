import { sqlite } from '@/db/sqlite';
import { curatedByNumber } from '@/lib/ling-curated';
import type { SpeedrunPoolItem } from '@/lib/speedrun';

/** Judgeable Line 500 problems: the `ready` test of lib/server/study-library.ts. */
export function speedrunPool(): SpeedrunPoolItem[] {
  const rows = sqlite()
    .prepare(
      `SELECT l.number, l.title_zh AS titleZh, l.title_en AS titleEn, l.judge_problem_id AS id
       FROM study_library l JOIN oj_problems p ON p.id=l.judge_problem_id
       WHERE p.published=1 AND l.verified_hash=l.content_hash || ':' || p.current_version_id`,
    )
    .all() as { number: number; titleZh: string; titleEn: string; id: string }[];
  return rows.flatMap((row) => {
    const entry = curatedByNumber.get(row.number);
    return entry
      ? [{ ...row, section: entry.sectionSlug, reason: entry.reason, reasonEn: entry.reasonEn }]
      : [];
  });
}
