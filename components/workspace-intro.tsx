'use client';

import { useLanguage, useT } from '@/lib/i18n';
import { homeResources } from '@/lib/home-resources';
import { homeCopy } from '@/lib/seo';
import Link from 'next/link';
import '@/app/bank-home.css';

/** Visible to readers as well as crawlers, including before bootstrap completes. */
export function WorkspaceIntro({ hasTrackTitle = false }: { hasTrackTitle?: boolean }) {
  const Heading = hasTrackTitle ? 'strong' : 'h1';
  const copy = homeCopy(useLanguage());
  return (
    <section className="bank-intro" aria-labelledby="workspace-intro-title">
      <Heading id="workspace-intro-title">{copy.heading}</Heading>
      <p>{copy.intro}</p>
    </section>
  );
}

export function WorkspaceResources({ companies }: { companies: string[] }) {
  const t = useT();
  const groups = homeResources(useLanguage(), companies);
  return (
    <nav
      className="bank-resources"
      aria-label={t('题库与面试准备', 'Practice and interview preparation')}
    >
      {groups.map(({ title, links }) => (
        <div key={title}>
          <h2>{title}</h2>
          <ul>
            {links.map(({ href, label }) => (
              <li key={href}>
                <Link prefetch={false} href={href}>{label}</Link>
              </li>
            ))}
          </ul>
        </div>
      ))}
    </nav>
  );
}
