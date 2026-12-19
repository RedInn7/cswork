import Link from 'next/link';
import { oaProblemPath } from '@/lib/oa-company-brands';
import { SITE_NAME } from '@/lib/seo';
import { pageMetadata } from '@/lib/server/seo';
import { recentAdditions } from '@/lib/server/company-insights';
import { memberExperiencePath, memberIdOf } from '@/lib/server/experience-submissions';
import { requestLocale } from '@/lib/server/locale';
import { PUBLIC_LIBRARY_TYPES, PUBLIC_LIBRARY_TYPES_ZH } from '@/lib/server/public-library';

/** /library?view=recent: what the last 30 days added (lib/server/company-insights.ts). */
const DAYS = 30;
const title = (zh: boolean) => (zh ? `最近 ${DAYS} 天新增` : `Added in the last ${DAYS} days`);

export async function recentMetadata() {
  const zh = (await requestLocale()) === 'zh';
  return {
    ...await pageMetadata({
      title: `${title(zh)} | ${SITE_NAME}`,
      description: zh
        ? '最近新增的面经、面试题、学员投稿和可在线评测的 OA 真题。'
        : 'The latest interview experiences, questions, member posts and judgeable OA problems on CSWork.',
      path: '/library?view=recent',
    }),
    // A rolling list of pages that are indexed on their own.
    robots: { index: false, follow: true },
  };
}

export async function RecentView() {
  const zh = (await requestLocale()) === 'zh';
  const labels = zh ? PUBLIC_LIBRARY_TYPES_ZH : PUBLIC_LIBRARY_TYPES;
  const recent = await recentAdditions(undefined, DAYS);
  const counts = Object.entries(labels)
    .map(([type, label]) => ({ type, label, count: recent.libraryCounts[type] }))
    .filter(({ count }) => count > 0);
  const libraryTotal = counts.reduce((total, item) => total + item.count, 0);
  const day = (iso: string | null) => (iso ? iso.slice(0, 10) : '');
  return (
    <div lang={zh ? 'zh-CN' : 'en'}>
      <div className="public-library-intro">
        <p className="public-library-eyebrow">{zh ? '上新' : 'JUST ADDED'}</p>
        <h1>{title(zh)}</h1>
        <p>
          {zh
            ? `自 ${day(recent.since)} 起，新增面试题和面经 ${libraryTotal} 条、学员面经 ${recent.membersTotal} 篇、OA 真题 ${recent.oaTotal} 道。`
            : `Since ${day(recent.since)}, we added ${libraryTotal} interview entries, ${recent.membersTotal} member experiences and ${recent.oaTotal} judgeable OA problems.`}
        </p>
      </div>
      <nav className="public-library-filters" aria-label={zh ? '面试内容分类' : 'Interview categories'}>
        <Link href="/library" prefetch={false}>
          {zh ? '全部' : 'All'}
        </Link>
        <Link href="/library?view=recent" aria-current="page" prefetch={false}>
          {zh ? '最近新增' : 'Recently added'}
        </Link>
        {counts.map(({ type, label, count }) => (
          <a key={type} href={`/library?type=${type}`}>
            {label} <span className="recent-n">{count}</span>
          </a>
        ))}
      </nav>

      {!!recent.oa.length && (
        <section className="recent-section" aria-labelledby="recent-oa">
          <h2 id="recent-oa">{zh ? '新上线的 OA 真题' : 'New judgeable OA problems'}</h2>
          <ol className="public-library-list">
            {recent.oa.map((p) => (
              <li key={p.id}>
                <p className="public-library-label">
                  {p.company} · #{p.number} · {day(p.at)}
                </p>
                <h3>
                  <a href={oaProblemPath(p.companySlug, p.id)}>{p.title}</a>
                </h3>
              </li>
            ))}
          </ol>
        </section>
      )}

      {!!recent.members.length && (
        <section className="recent-section" aria-labelledby="recent-members">
          <h2 id="recent-members">{zh ? '审核通过的学员面经' : 'Approved member experiences'}</h2>
          <ol className="public-library-list">
            {recent.members.map((m) => (
              <li key={m.slug}>
                <p className="public-library-label">
                  {m.company.name} · {day(m.publishedAt)}
                </p>
                <h3>
                  <a href={memberExperiencePath(memberIdOf(m.slug)!)}>{m.title}</a>
                </h3>
                {m.summary && <p>{m.summary}</p>}
              </li>
            ))}
          </ol>
        </section>
      )}

      <section className="recent-section" aria-labelledby="recent-library">
        <h2 id="recent-library">{zh ? '新增面试题与面经' : 'New interview questions and experiences'}</h2>
        {recent.library.length ? (
          <ol className="public-library-list">
            {recent.library.map((item) => (
              <li key={`${item.type}/${item.slug}`}>
                <p className="public-library-label">
                  {labels[item.type]}
                  {item.company ? ` · ${item.company}` : ''} · {day(item.at)}
                </p>
                <h3>
                  <a href={item.path}>{item.title}</a>
                </h3>
              </li>
            ))}
          </ol>
        ) : (
          <p className="public-library-empty">{zh ? '这段时间没有新增内容。' : 'Nothing new in this period.'}</p>
        )}
      </section>
    </div>
  );
}
