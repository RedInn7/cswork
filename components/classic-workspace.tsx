'use client';
import { Suspense, useEffect, useRef } from 'react';
import { useWorkspace } from './use-workspace';
import { LoginDialog } from './account';
import { NotificationsPane } from './lms-notifications';
import {
  Dialog,
  DialogContent,
  DialogHeader,
  DialogTitle,
  DialogDescription,
} from './ui/dialog';
import { openCommandPalette } from './command-palette';
import { ThemeToggle } from './theme-toggle';
import { EnrollmentClaim } from './enrollment';
import { CheckoutFeedback } from './checkout-feedback';
import { LANGUAGES, asLanguage, setLocale } from '@/lib/i18n';
import '@/app/classic-workspace.css';

export function ClassicWorkspace() {
  const {
    boot,
    coursesInNav,
    language,
    view,
    params,
    login,
    setLogin,
    notificationOpen,
    setNotificationOpen,
    navigate,
    refresh,
    loading,
    unread,
    content,
  } = useWorkspace(true);
  const menu = useRef<HTMLDetailsElement>(null);
  useEffect(() => {
    const close = (e: Event) => {
      if (menu.current && !menu.current.contains(e.target as Node))
        menu.current.open = false;
    };
    // Shared panels also contain ordinary anchors (including "open in new tab").
    // Only rebase workspace links, leaving standalone pages and other origins alone.
    function routeLink(event: Event) {
      if (!(event.target instanceof Element)) return;
      const anchor = event.target.closest<HTMLAnchorElement>('a[href^="/?"]');
      if (!anchor) return;
      const url = new URL(anchor.href);
      if (url.origin === location.origin && url.searchParams.has('view'))
        anchor.href = location.pathname + url.search + url.hash;
    }
    const actions = ['click', 'auxclick', 'contextmenu'];
    for (const type of actions)
      document.addEventListener(type, routeLink, true);
    document.addEventListener('click', close);
    return () => {
      document.removeEventListener('click', close);
      for (const type of actions)
        document.removeEventListener(type, routeLink, true);
    };
  }, []);
  const item = (key: string, title: string) => (
    <button
      type="button"
      aria-current={view === key ? 'page' : undefined}
      onClick={() => {
        if (menu.current) menu.current.open = false;
        navigate(key);
      }}
    >
      {title}
    </button>
  );
  return (
    <div className="classic-work">
      <header className="classic-bar">
        <a className="classic-brand" href="/sduoj#/home">
          CSWORK
        </a>
        <a href="/sduoj#/problem">题库</a>
        <a href="/sduoj#/sql">SQL 专项</a>
        <a href="/sduoj#/submission">提交记录</a>
        <details ref={menu}>
          <summary>更多</summary>
          <nav aria-label="更多功能">
            <a href="/sduoj/work?view=problems">专题训练</a>
            {item('mock', '模拟 OA')}
            {item('status', '评测状态')}
            {item('progress', '我的进度')}
            {item('review-session', '今日复习')}
            {item('questions', '面试题')}
            {item('experiences', '面经')}
            <a href="/almanac">面试黄历</a>
            {coursesInNav && item('courses', '我的课程')}
            {coursesInNav && item('reviews', '代码评审')}
            {coursesInNav && item('releases', '课程更新')}
            {boot.person?.role === 'teacher' && item('teacher', '教师工作台')}
            {boot.person?.role === 'teacher' && item('metrics', '运营数据')}
            <button
              onClick={() => {
                if (menu.current) menu.current.open = false;
                openCommandPalette();
              }}
            >
              搜索
            </button>
            <button
              onClick={() => {
                if (menu.current) menu.current.open = false;
                if (boot.person) setNotificationOpen(true);
                else setLogin(true);
              }}
            >
              消息{unread ? ' (' + unread + ')' : ''}
            </button>
            <select
              value={language}
              aria-label="语言"
              onChange={(e) => setLocale(asLanguage(e.target.value))}
            >
              {LANGUAGES.map((l) => (
                <option key={l.value} value={l.value}>
                  {l.label}
                </option>
              ))}
            </select>
            <ThemeToggle />
          </nav>
        </details>
        {!loading &&
          (boot.person ? (
            item('account', boot.person.name || '账号设置')
          ) : (
            <button onClick={() => setLogin(true)}>登录</button>
          ))}
      </header>
      <main
        id="main-content"
        className={
          'page ' + (['lesson', 'problem'].includes(view) ? 'page-wide' : '')
        }
      >
        {params.auth_error && <p role="alert">登录未完成，请重试。</p>}
        {params.payment === 'success' && boot.person && params.session_id && (
          <CheckoutFeedback sessionId={params.session_id} refresh={refresh} />
        )}
        {!loading && (
          <EnrollmentClaim
            person={boot.person}
            onSuccess={refresh}
            onLogin={() => setLogin(true)}
          />
        )}
        <Suspense fallback={<output>加载中…</output>}>{content()}</Suspense>
      </main>
      <LoginDialog
        open={login}
        close={() => setLogin(false)}
        boot={boot}
        onSuccess={refresh}
      />
      <Dialog open={notificationOpen} onOpenChange={setNotificationOpen}>
        <DialogContent className="wide-dialog">
          <DialogHeader>
            <DialogTitle>消息</DialogTitle>
            <DialogDescription>作业评审和课程更新</DialogDescription>
          </DialogHeader>
          {notificationOpen && boot.person && (
            <NotificationsPane
              refresh={refresh}
              navigate={navigate}
              close={() => setNotificationOpen(false)}
            />
          )}
        </DialogContent>
      </Dialog>
    </div>
  );
}
