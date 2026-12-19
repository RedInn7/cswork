import { notFound } from 'next/navigation';
import { cache } from 'react';
import Link from 'next/link';
import { pageMetadata } from '@/lib/server/seo';
import { requestLocale } from '@/lib/server/locale';
import { RecentView, recentMetadata } from './recent';
import {
  PUBLIC_LIBRARY_TYPES,
  PUBLIC_LIBRARY_TYPES_ZH,
  parsePublicLibraryQuery,
  publicLibraryList,
  publicLibraryListPath,
  publicLibraryPath,
  type PublicLibraryType,
} from '@/lib/server/public-library';

type Props = {
  searchParams: Promise<Record<string, string | string[] | undefined>>;
};
const readPage = cache((type: PublicLibraryType | undefined, page: number) =>
  publicLibraryList({ type, page }),
);

async function load(searchParams: Props['searchParams']) {
  const params = await searchParams;
  const query = parsePublicLibraryQuery(params);
  if (!query) notFound();
  if (params.view === 'recent') return null;
  const result = readPage(query.type, query.page);
  if (!result) notFound();
  const zh = (await requestLocale()) === 'zh';
  const labels = zh ? PUBLIC_LIBRARY_TYPES_ZH : PUBLIC_LIBRARY_TYPES;
  const title = query.type ? labels[query.type] : zh ? '面试题与面经' : 'Interview questions and experiences';
  const introduction = zh
    ? '按类别浏览编程题、技术面试题和求职者分享的面试经历。'
    : 'Browse coding problems, technical interview questions and interview experiences shared by candidates.';
  return { query, result, zh, labels, title, introduction };
}

export async function generateMetadata({ searchParams }: Props) {
  const page = await load(searchParams);
  if (!page) return recentMetadata();
  const { query, zh, title, introduction } = page;
  const suffix = zh ? ` · 第 ${query.page} 页` : ` · Page ${query.page}`;
  return pageMetadata({
    title: title + (query.page > 1 ? suffix : ''),
    description: introduction,
    path: publicLibraryListPath(query),
  });
}

export default async function LibraryPage({ searchParams }: Props) {
  const page = await load(searchParams);
  if (!page) return <RecentView />;
  const { query, result, zh, labels, title, introduction } = page;
  return (
    <>
      <div className="public-library-intro">
        <h1>{title}</h1>
        <p>{introduction}</p>
      </div>
      <nav className="public-library-filters" aria-label={zh ? '面试内容分类' : 'Interview categories'}>
        <Link
          href="/library"
          prefetch={false}
          aria-current={!query.type ? 'page' : undefined}
        >
          {zh ? '全部' : 'All'}
        </Link>
        <Link href="/library?view=recent" prefetch={false}>
          {zh ? '最近新增' : 'Recently added'}
        </Link>
        {Object.entries(labels).map(([type, label]) => (
          <a
            key={type}
            href={`/library?type=${type}`}
            aria-current={query.type === type ? 'page' : undefined}
          >
            {label}
          </a>
        ))}
      </nav>
      <p className="public-library-count">
        {zh
          ? `共 ${result.total.toLocaleString('zh-CN')} 条 · 第 ${query.page} 页，共 ${result.pages} 页`
          : `${result.total.toLocaleString('en-US')} entries · Page ${query.page} of ${result.pages}`}
      </p>
      {result.items.length ? (
        <ol className="public-library-list">
          {result.items.map((item) => (
            <li key={`${item.type}/${item.slug}`}>
              <p className="public-library-label">
                {labels[item.type]}
                {item.company ? ` · ${item.company}` : ''}
              </p>
              <h2>
                <a href={publicLibraryPath(item.type, item.slug)}>
                  {item.title}
                </a>
              </h2>
              {item.summary && <p>{item.summary}</p>}
            </li>
          ))}
        </ol>
      ) : (
        <p className="public-library-empty">
          {zh ? '此分类暂无内容。' : 'No entries yet.'}{' '}
          <Link href="/?view=problems" prefetch={false}>
            {zh ? '去题库练习' : 'Open the problem bank'}
          </Link>
        </p>
      )}
      <nav className="public-library-pagination" aria-label={zh ? '分页' : 'Pages'}>
        {query.page > 1 ? (
          <a
            rel="prev"
            href={publicLibraryListPath({ ...query, page: query.page - 1 })}
          >
            ← {zh ? '上一页' : 'Previous page'}
          </a>
        ) : (
          <span />
        )}
        {query.page < result.pages && (
          <a
            rel="next"
            href={publicLibraryListPath({ ...query, page: query.page + 1 })}
          >
            {zh ? '下一页' : 'Next page'} →
          </a>
        )}
      </nav>
    </>
  );
}
