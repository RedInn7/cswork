import '../mock-oa/mock-oa-public.css';
import './flowchart.css';
import Link from 'next/link';
import type { Metadata } from 'next';
import { SITE_URL, breadcrumbJsonLd } from '@/lib/seo';
import { pageMetadata } from '@/lib/server/seo';
import { requestLocale } from '@/lib/server/locale';
import { FlowchartWalk } from './walk';

const copy = {
  en: {
    title: 'Which algorithm pattern? A yes/no decision tree · CSWork',
    description: 'Stuck on which technique a coding problem needs? Answer yes-or-no questions about the input and the ask, one at a time, and land on the matching topic of Ling’s Curated 500 with a one-line reason, its practice problems.',
    kicker: 'PATTERN FINDER · DECISION TREE',
    h1: 'Not sure which pattern a problem needs? Answer yes or no.',
    lead: 'Start with the shape of the input, then what the problem asks for. A few answers later you reach one of the 35 stops on Ling’s Curated 500: why it fits, its practice problems. It is a first guess, not a rule; some problems mix two patterns.',
    practise: 'Open the problem list',
  },
  zh: {
    title: '解题思路决策树：这道题该用什么算法？ · CSWork',
    description: '读完题不知道用什么方法？逐个回答关于输入和问法的是非题，就能定位到灵神题单精选里对应的专题，了解选择理由并练习对应的题目。',
    kicker: '解题思路 · 决策树',
    h1: '读完题不知道用什么方法？回答几个是或否。',
    lead: '先看输入长什么样，再看题目问什么。几个回答之后，你会落到灵神题单精选 35 个专题中的一站：为什么是它、去哪刷题。这只是第一猜测，不是定理，有些题要组合两种方法。',
    practise: '打开题单',
  },
};

export async function generateMetadata(): Promise<Metadata> {
  const c = copy[await requestLocale()];
  return await pageMetadata({ title: c.title, description: c.description, path: '/flowchart' });
}

export default async function FlowchartPage() {
  const zh = (await requestLocale()) === 'zh',
    c = copy[zh ? 'zh' : 'en'];
  return (
    <div className="mock-public flow-page" lang={zh ? 'zh-CN' : 'en'}>
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{
          __html: JSON.stringify({
            '@context': 'https://schema.org',
            '@type': 'WebPage',
            name: c.title,
            description: c.description,
            url: `${SITE_URL}/flowchart`,
            inLanguage: zh ? 'zh-CN' : 'en',
          }).replace(/</g, '\\u003c'),
        }}
      />
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{
          __html: breadcrumbJsonLd([
            { name: 'CSWork', path: '/' },
            { name: zh ? '解题思路决策树' : 'Pattern decision tree', path: '/flowchart' },
          ]),
        }}
      />
      <header className="mock-public-header">
        <Link className="mock-public-brand" href="/" prefetch={false}>
          cswork<span> / {zh ? '解题思路' : 'patterns'}</span>
        </Link>
        <Link href="/?view=problems" prefetch={false}>
          {c.practise} <span aria-hidden="true">↗</span>
        </Link>
      </header>
      <main className="mock-public-main" id="main-content">
        <section className="mock-public-hero">
          <p className="mock-public-kicker">{c.kicker}</p>
          <h1>{c.h1}</h1>
          <p>{c.lead}</p>
        </section>
        <FlowchartWalk zh={zh} />
      </main>
      <footer className="mock-public-footer">
        <Link href="/?view=problems" prefetch={false}>
          {zh ? '灵神题单精选' : 'Ling’s Curated 500'}
        </Link>
        <Link href="/topics" prefetch={false}>
          {zh ? '算法专题' : 'Algorithm topics'}
        </Link>
        <Link href="/privacy" prefetch={false}>
          {zh ? '隐私说明' : 'Privacy'}
        </Link>
      </footer>
    </div>
  );
}
