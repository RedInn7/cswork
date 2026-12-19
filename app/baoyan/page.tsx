import '../library/library.css';
import '../topics/topics.css';
import Link from 'next/link';
import { Suspense } from 'react';
import track from '@/lib/content/baoyan.json';
import { problemAppHref } from '@/lib/classic-lists';
import { SITE_NAME, breadcrumbJsonLd } from '@/lib/seo';
import { pageMetadata } from '@/lib/server/seo';
import { requestLocale } from '@/lib/server/locale';
import { LibraryPageView } from '../library/page-view';

const N = track.problems.length;
const SCHOOLS = track.groups.length;
const COPY = {
  zh: {
    title: `保研机试真题：高校计算机夏令营与预推免上机题 ${N} 道，在线判题 | ${SITE_NAME}`,
    description:
      '国内高校计算机相关学院夏令营、预推免和九月推免上机考试的题目，按学校分组，每题标注年份、学院和阶段。题面和测试数据由 CSWork 依据公开的原题或考生回忆重新编写，并注明出处。标准输入输出，Python、C++、Java、Go 都能提交，在线判题。',
    eyebrow: `保研机试 · ${SCHOOLS} 所高校 · ${N} 题`,
    heading: '按学校刷保研机试真题。',
    crumb: '保研机试',
    open: '打开保研机试练习',
  },
  en: {
    title: `Grad Exam (CN): ${N} Coding Test Problems from Chinese University Recommendation Exams | ${SITE_NAME}`,
    description:
      "Problems from the coding tests of Chinese universities' computer science summer camps, pre-admission and September recommendation rounds, grouped by school and labelled with year, college and stage. CSWork rewrote each statement and its tests from the published original or from candidates' recollections, and names the source. Standard input and output; submit in Python, C++, Java or Go, judged online.",
    eyebrow: `GRAD EXAM (CN) · ${SCHOOLS} UNIVERSITIES · ${N} PROBLEMS`,
    heading: 'Practice graduate recommendation coding tests, school by school.',
    crumb: 'Grad Exam (CN)',
    open: 'Practice the grad exam track',
  },
};

export async function generateMetadata() {
  const c = COPY[await requestLocale()];
  return await pageMetadata({ title: c.title, description: c.description, path: '/baoyan' });
}

/** Public index of the 保研机试 track; the problems themselves open in the app (components/baoyan.tsx). */
export default async function BaoyanPage() {
  const zh = (await requestLocale()) === 'zh';
  const c = COPY[zh ? 'zh' : 'en'];
  const problems = new Map(track.problems.map((item, index) => [item.id, { ...item, number: index + 1 }] as const));
  return (
    <div className="public-library topics-public" lang={zh ? 'zh-CN' : 'en'}>
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{
          __html: breadcrumbJsonLd([
            { name: SITE_NAME, path: '/' },
            { name: c.crumb, path: '/baoyan' },
          ]),
        }}
      />
      <header className="public-library-header">
        <Link className="public-library-brand" href="/" prefetch={false}>
          cswork<span> / {zh ? '保研机试' : 'grad exam'}</span>
        </Link>
        <Link href="/?view=problems&library=by" prefetch={false}>
          {c.open} <span aria-hidden="true">↗</span>
        </Link>
      </header>
      <main className="public-library-main" id="main-content">
        <div className="public-library-intro">
          <p className="public-library-eyebrow">{c.eyebrow}</p>
          <h1>{c.heading}</h1>
          <p>{c.description}</p>
        </div>
        <div className="topics-map">
          {track.groups.map((group) => (
            <section className="topics-group" key={group.key} aria-labelledby={`by-group-${group.key}`}>
              <h2 id={`by-group-${group.key}`}>
                <span>{zh ? group.zh : group.en}</span>
                <span className="topics-group-range">{group.ids.length}</span>
              </h2>
              <ol className="topics-line">
                {group.ids.map((id) => {
                  const item = problems.get(id)!;
                  return (
                    <li key={id}>
                      <a href={problemAppHref(id)}>
                        <span className="topics-no" aria-hidden="true">
                          {item.number}
                        </span>
                        <span className="topics-stop-name">{zh ? item.titleZh : item.titleEn}</span>
                        <span className="topics-stop-pattern">{zh ? item.tagZh : item.tagEn}</span>
                      </a>
                    </li>
                  );
                })}
              </ol>
            </section>
          ))}
        </div>
      </main>
      <footer className="public-library-footer">
        <Link href="/topics" prefetch={false}>
          {zh ? '模板速查' : 'Templates'}
        </Link>
        <Link href="/roadmap" prefetch={false}>
          {zh ? '路线图' : 'Roadmap'}
        </Link>
        <Link href="/library" prefetch={false}>
          {zh ? '面试资料库' : 'Library'}
        </Link>
        <Link href="/privacy" prefetch={false}>
          {zh ? '隐私' : 'Privacy'}
        </Link>
      </footer>
      <Suspense fallback={null}>
        <LibraryPageView />
      </Suspense>
    </div>
  );
}
