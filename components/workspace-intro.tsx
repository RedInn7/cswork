'use client';

import { useLanguage, useT } from '@/lib/i18n';
import { homeResources } from '@/lib/home-resources';
import { homeCopy } from '@/lib/seo';
import Link from 'next/link';
import '@/app/bank-home.css';

/** Visible to readers as well as crawlers, including before bootstrap completes. */
export function WorkspaceIntro() {
  const copy = homeCopy(useLanguage());
  return (
    <section className="bank-intro bank-cover" aria-labelledby="workspace-intro-title">
      <h1 id="workspace-intro-title">{copy.heading}</h1>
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
      aria-label={t('公开学习资料', 'Public learning resources')}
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
