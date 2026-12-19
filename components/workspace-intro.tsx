'use client';

import { useLanguage, useT } from '@/lib/i18n';
import { homeCopy } from '@/lib/seo';
import Link from 'next/link';
import '@/app/bank-home.css';

/** Visible to readers as well as crawlers, including before bootstrap completes. */
export function WorkspaceIntro() {
  const copy = homeCopy(useLanguage());
  return (
    <section className="bank-intro" aria-labelledby="workspace-intro-title">
      <h1 id="workspace-intro-title">{copy.heading}</h1>
      <p>{copy.intro}</p>
    </section>
  );
}

export function WorkspaceResources() {
  const t = useT();
  return (
    <nav
      className="bank-resources"
      aria-label={t('公开学习资料', 'Public learning resources')}
    >
      <Link
        prefetch={false}
        className="underline underline-offset-4"
        href="/oa"
      >
        {t('免费 OA 真题', 'Free OA questions')}
      </Link>
      <Link
        prefetch={false}
        className="underline underline-offset-4"
        href="/topics"
      >
        {t('免费算法题', 'Free algorithm problems')}
      </Link>
      <Link
        prefetch={false}
        className="underline underline-offset-4"
        href="/library"
      >
        {t('浏览面试资料', 'Browse interview resources')}
      </Link>
      <Link
        prefetch={false}
        className="underline underline-offset-4"
        href="/library?type=algorithm"
      >
        {t('算法专题', 'Algorithm tutorials')}
      </Link>
      <Link
        prefetch={false}
        className="underline underline-offset-4"
        href="/library?type=guide"
      >
        {t('公司面试指南', 'Company interview guides')}
      </Link>
      <Link
        prefetch={false}
        className="underline underline-offset-4"
        href="/library?type=experience"
      >
        {t('面试经历', 'Interview experiences')}
      </Link>
    </nav>
  );
}
