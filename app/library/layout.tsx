import './library.css';
import Link from 'next/link';
import { JoinCommunity } from '../community-link';
import { PaletteButton } from '@/components/command-palette';
import { Suspense } from 'react';
import { LibraryPageView } from './page-view';
import { requestLocale } from '@/lib/server/locale';

export default async function LibraryLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  const zh = (await requestLocale()) === 'zh';
  return (
    <div className="public-library" lang={zh ? 'zh-CN' : 'en'}>
      <header className="public-library-header">
        <Link className="public-library-brand" href="/" prefetch={false}>
          cswork<span> / {zh ? '面试' : 'Interviews'}</span>
        </Link>
        <PaletteButton className="public-library-search" />
        <Link href="/?view=problems" prefetch={false}>
          {zh ? '去题库练习' : 'Open problem bank'} <span aria-hidden="true">↗</span>
        </Link>
      </header>
      <main className="public-library-main" id="main-content">
        {children}
      </main>
      <footer className="public-library-footer">
        <Link href="/library" prefetch={false}>
          {zh ? '面试题与面经' : 'Interview questions and experiences'}
        </Link>
        <Link href="/topics" prefetch={false}>
          {zh ? '代码模板' : 'Code templates'}
        </Link>
        <JoinCommunity zh={zh} />
        <Link href="/privacy" prefetch={false}>
          {zh ? '隐私说明' : 'Privacy'}
        </Link>
      </footer>
      {/* useSearchParams: no static-render bailout for the rest of the layout. */}
      <Suspense fallback={null}>
        <LibraryPageView />
      </Suspense>
    </div>
  );
}
