'use client';

import { ArrowRight } from 'lucide-react';
import { classicList, classicListAppHref } from '@/lib/classic-lists';
import { useT } from '@/lib/i18n';
import type { Navigate } from './learning';

export function planArt(slug: string) {
  switch (slug) {
    case 'sword-offer':
    case 'cracking-the-coding-interview':
      return 'book';
    case 'leetcode-hot-100':
    case 'grind-75':
      return 'hot';
    default:
      return 'interview';
  }
}

export function FeaturedPlans({ navigate }: { navigate: Navigate }) {
  const t = useT();
  return (
    <nav
      className="featured-plans"
      aria-label={t('精选题单', 'Featured study plans')}
    >
      {['leetcode-hot-100', 'top-interview-150', 'sword-offer'].map((slug) => {
        const list = classicList(slug)!;
        const count = list.groups.reduce(
          (sum, group) => sum + (group.numbers ?? group.refs ?? []).length,
          0,
        );
        const title = list.refLabel
          ? t('剑指 Offer', 'Coding Interviews')
          : t(list.nameZh, list.nameEn);
        const compact =
          slug === 'leetcode-hot-100'
            ? t('热题 100', 'Hot 100')
            : slug === 'top-interview-150'
              ? t('面试 150', 'Top 150')
              : t('剑指 Offer', 'Offer');
        return (
          <a
            key={slug}
            href={classicListAppHref(slug)}
            aria-label={title}
            data-plan={planArt(slug)}
            onClick={(event) => {
              if (
                event.metaKey ||
                event.ctrlKey ||
                event.shiftKey ||
                event.altKey
              )
                return;
              event.preventDefault();
              navigate('problems', { library: slug });
            }}
          >
            <strong>{title}</strong>
            <strong className="featured-compact">{compact}</strong>
            <span>
              {t(
                `${list.groups.length} 个专题 · ${count} 道题`,
                `${list.groups.length} topics · ${count} problems`,
              )}
            </span>
            <span className="featured-open">
              {t('查看题单', 'View list')}
              <ArrowRight size={14} aria-hidden />
            </span>
          </a>
        );
      })}
    </nav>
  );
}
