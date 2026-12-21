'use client';
import {
  lazy,
  Suspense,
  type ReactNode,
  useCallback,
  useEffect,
  useLayoutEffect,
  useRef,
  useState,
} from 'react';
import {
  Activity,
  BarChart3,
  MessagesSquare,
  ScrollText,
  BookOpen,
  CalendarDays,
  Code2,
  Bell,
  Languages,
  Menu,
  X,
  ArrowRight,
  Terminal,
  Search,
  Settings,
  Inbox,
  Timer,
  TrendingUp,
} from 'lucide-react';
import type { LucideIcon } from 'lucide-react';
import {
  SidebarProvider,
  Sidebar,
  SidebarHeader,
  SidebarContent,
  SidebarFooter,
  SidebarMenu,
  SidebarMenuItem,
  SidebarMenuButton,
  SidebarGroup,
  SidebarGroupLabel,
  SidebarInset,
  SidebarTrigger,
  useSidebar,
} from '@/components/ui/sidebar';
import { Button } from '@/components/ui/button';
import { Sheet, SheetClose, SheetContent, SheetTitle } from '@/components/ui/sheet';
import {
  Dialog,
  DialogContent,
  DialogHeader,
  DialogTitle,
  DialogDescription,
} from '@/components/ui/dialog';
import { openCommandPalette, PaletteKey, setPaletteSignedOut } from './command-palette';
import {
  api,
  bootIdentity,
  mergeLiteBoot,
  type Boot,
} from '@/lib/types';
import {
  CourseList,
  LessonReader,
  ProblemList,
  ProblemWorkspace,
  Empty,
  loadFailed,
  type Navigate,
} from './learning';
import { JudgeStatus } from './judge-status';
import { languagePath } from '@/lib/language';
import { isRetiredContentType } from '@/lib/interview-content';
import { asLanguage, htmlLang, LANGUAGES, setLocale, useLanguage, useLocale, useT } from '@/lib/i18n';
import { pageView as beaconPageView, track } from '@/lib/analytics';
import { englishMessage } from '@/lib/messages-en';
import { ContentDetail, ContentList, contentSection } from './content-library';
import { WorkspaceIntro, WorkspaceResources } from './workspace-intro';
import { workspaceTitle } from '@/lib/seo';
import { problemTitle } from '@/lib/problems';
import { ReviewsView, ReleasesView } from './support';
import { LoginDialog, AccountView } from './account';
import { registerAcademyTools } from '@/lib/webmcp';
import Link from 'next/link';
import { CheckoutFeedback } from './checkout-feedback';
import { EnrollmentClaim } from './enrollment';
import { NotificationsPane } from './lms-notifications';
import { ThemeToggle } from './theme-toggle';
import { DailyGoal } from './daily-goal';
import '@/app/lms.css';
import '@/app/practice-nav.css';
// Teacher-only screens load on first visit instead of shipping in the main chunk.
const TeacherView = lazy(() =>
  import('./teacher').then((m) => ({ default: m.TeacherView }), loadFailed),
);
const GiftRedeemPage = lazy(() =>
  import('./course-gift').then((m) => ({ default: m.GiftRedeemPage }), loadFailed),
);
const MockOa = lazy(() =>
  import('./mock-oa').then((m) => ({ default: m.MockOa }), loadFailed),
);
const MyProgress = lazy(() =>
  import('./my-progress').then((m) => ({ default: m.MyProgress }), loadFailed),
);
const ReviewSession = lazy(() =>
  import('./review-session').then((m) => ({ default: m.ReviewSession }), loadFailed),
);
const OwnerMetrics = lazy(() =>
  import('./owner-metrics').then((m) => ({ default: m.OwnerMetrics }), loadFailed),
);
// Practice is the product's centre: the problem bank leads and is the landing view.
// [icon, zh label, en label, view or page path]
type NavItem = [LucideIcon, string, string, string];
const practiceNav: NavItem[] = [
  [Code2, '算法题库', 'Problem Bank', 'problems'],
  [Timer, '模拟 OA', 'Mock OA', 'mock'],
  [Activity, '评测状态', 'Status', 'status'],
  [TrendingUp, '我的进度', 'My progress', 'progress'],
];
const interviewNav: NavItem[] = [
  [MessagesSquare, '面试题', 'Interview Questions', 'questions'],
  [ScrollText, '面经', 'Experiences', 'experiences'],
  [BookOpen, '我的课程', 'My Courses', 'courses'],
  // A page of its own, not a workspace view: a key starting with / renders as a link.
  [CalendarDays, '面试黄历', 'Interview Almanac', '/almanac'],
];
const nav = [...practiceNav, ...interviewNav];
const bankLinks = nav.filter(([, , , key]) =>
  ['problems', 'mock', 'questions', 'experiences'].includes(key),
);
const retiredView = (view: string | undefined, type: string | undefined) =>
  view === 'resources' || (view === 'content' && isRetiredContentType(type));
/** Views that only show teaching courses. */
const courseViews = ['courses'];
const initial: Boot = {
  person: null,
  courses: [],
  problems: [],
  progress: [],
  submissions: [],
  notifications: [],
  services: {},
};
function pageView() {
  const p = new URLSearchParams(location.search),
    view = p.get('view') || 'problems',
    content = view === 'content';
  // Owner dashboard only: GA4 counts these pushState page views itself.
  beaconPageView({
    view,
    type: content ? p.get('type') : null,
    slug: content ? p.get('slug') : null,
  });
}
export function Academy({ companies }: { companies: string[] }) {
  const language = useLanguage(),
    locale = useLocale(),
    t = useT();
  useEffect(() => {
    document.documentElement.lang = htmlLang(language);
  }, [language]);
  const [boot, setBoot] = useState<Boot>(initial),
    [loading, setLoading] = useState(true),
    [error, setError] = useState(''),
    [view, setView] = useState('problems'),
    [bankMenuOpen, setBankMenuOpen] = useState(false),
    [bankVisit, setBankVisit] = useState(0),
    [params, setParams] = useState<Record<string, string>>({}),
    [login, setLogin] = useState(false),
    [notificationOpen, setNotificationOpen] = useState(false);
  const refresh = useCallback(async () => {
    const next = await api<Boot>('bootstrap');
    setBoot(next);
    setLoading(false);
    setError('');
  }, []);
  const personId = boot.person?.id,
    identity = bootIdentity(boot);
  useEffect(() => {
    if (!loading) setPaletteSignedOut(!personId);
  }, [loading, personId]);
  // Periodic and post-submission refreshes only need personal data; the problem
  // catalogue stays from the full load unless the identity changed.
  const refreshLite = useCallback(async () => {
    const next = await api<Boot>('bootstrap?lite=1');
    if (bootIdentity(next) !== identity) return refresh();
    setBoot((prev) => mergeLiteBoot(prev, next) ?? prev);
    setError('');
  }, [identity, refresh]);
  useEffect(() => {
    // oxlint-disable-next-line react/react-compiler -- Initial bootstrap and the history subscription synchronize this SPA with external browser state.
    refresh().catch((e) => {
      setError(e.message);
      setLoading(false);
    });
    const sync = () => {
      const url = new URL(location.href);
      const route = Object.fromEntries(url.searchParams);
      // Old bookmarks and history entries must not pass article filters to the
      // bank. Preserve the language path, invitation fragment and history key.
      if (retiredView(route.view, route.type)) {
        url.search = '';
        if (!new URLSearchParams(url.hash.slice(1)).has('invite')) url.hash = '';
        history.replaceState(history.state, '', url);
      } else if (route.view === 'speedrun') {
        url.searchParams.delete('view');
        history.replaceState(history.state, '', url);
      }
      const p = Object.fromEntries(url.searchParams);
      setBankMenuOpen(false);
      setParams(p);
      setView(p.view || 'problems');
      if (!p.view || p.view === 'problems') setBankVisit((n) => n + 1);
      pageView();
    };
    sync();
    window.addEventListener('popstate', sync);
    return () => window.removeEventListener('popstate', sync);
  }, [refresh]);
  useEffect(() => {
    const loginAgain = (e: Event) => {
      e.preventDefault(); // Handled: callers outside academy fall back to the account page.
      setLogin(true);
    };
    window.addEventListener('cswork:auth-required', loginAgain);
    return () => window.removeEventListener('cswork:auth-required', loginAgain);
  }, []);
  useEffect(() => {
    if (!personId) return;
    // A full refresh every 10 minutes picks up newly published problems.
    let lastFull = Date.now();
    const update = () => {
      if (document.visibilityState !== 'visible') return;
      if (Date.now() - lastFull < 600000) void refreshLite().catch(() => {});
      else {
        lastFull = Date.now();
        void refresh().catch(() => {});
      }
    };
    const timer = setInterval(update, 45000);
    window.addEventListener('focus', update);
    document.addEventListener('visibilitychange', update);
    return () => {
      clearInterval(timer);
      window.removeEventListener('focus', update);
      document.removeEventListener('visibilitychange', update);
    };
  }, [personId, refresh, refreshLite]);
  const navigate: Navigate = useCallback((next, extra = {}) => {
    if (retiredView(next, extra.type)) {
      next = 'problems';
      extra = {};
    }
    const previous = new URLSearchParams(location.search);
    const switchingTrack = next === 'problems' &&
      (previous.get('view') || 'problems') === 'problems' &&
      (previous.get('library') || '') !== (extra.library || '');
    setBankMenuOpen(false);
    setView(next);
    // The bank writes filters with replaceState. Re-read them on navigation only,
    // even when two consecutive history entries both point at the bank.
    if (next === 'problems') setBankVisit((n) => n + 1);
    const home = next === 'problems' && !Object.keys(extra).length;
    setParams(home ? {} : { view: next, ...extra });
    history.pushState(
      null,
      '',
      (home
        ? languagePath(language, '/')
        : '/?' + new URLSearchParams({ view: next, ...extra })) +
        (new URLSearchParams(location.hash.slice(1)).has('invite')
          ? location.hash
          : ''),
    );
    pageView();
    if (!switchingTrack) window.scrollTo({ top: 0, behavior: 'instant' });
    window.dispatchEvent(new Event('cswork:analytics-navigation'));
  }, [language]);
  const bootRef = useRef(boot);
  useLayoutEffect(() => {
    bootRef.current = boot;
  }, [boot]);
  useEffect(
    () => registerAcademyTools(() => bootRef.current, navigate),
    [navigate],
  );
  const selectedProblem = boot.problems.find((p) => p.id === params.problem),
    // An opened library item belongs to its list's menu entry.
    navView = view === 'content' ? contentSection(params.type) : view,
    current = nav.find((n) => n[3] === navView),
    unread =
      boot.unreadNotifications ??
      boot.notifications.filter((n) => !n.read_at).length;
  // The server omits teaching courses hidden from this account (owner-only mode).
  const coursesHidden = !loading && boot.courses.length === 0;
  // The menu entry waits for a course to show: before the first load nothing says there is one,
  // and showing it meanwhile made it flash on every refresh for the accounts that have none.
  const coursesInNav = boot.courses.length > 0;
  const heading =
    (current && t(current[1], current[2])) ||
    (
      {
        lesson: t('课程学习', 'Course'),
        problem: t('算法题库', 'Problem Bank'),
        'review-session': t('今日复习', 'Review session'),
        reviews: t('代码评审', 'Code reviews'),
        releases: t('课程更新', 'Course updates'),
        teacher: t('教师工作台', 'Teacher dashboard'),
        metrics: t('运营数据', 'Analytics'),
        account: t('账号设置', 'Account settings'),
      } as Record<string, string>
    )[view] ||
    t('算法题库', 'Problem Bank');
  // The bare landing keeps the server's home title; other views name themselves.
  const pageName = !params.view
    ? undefined
    : view === 'problem' &&
        selectedProblem &&
        // OA English statements only arrive with the detail fetch; don't title an English tab in Chinese.
        (locale === 'zh' || selectedProblem.titleEn)
      ? problemTitle(selectedProblem)
      : heading;
  useEffect(() => {
    document.title = workspaceTitle(language, pageName);
  }, [language, pageName]);
  function content() {
    if (loading) return <output className="page-loading">{t('正在加载…', 'Loading…')}</output>;
    if (error && !boot.courses.length)
      return (
        <Empty
          title={t('学习空间暂时无法加载', "Couldn't load your workspace")}
          description={t(error, englishMessage(error))}
          action={
            <Button onClick={() => refresh().catch((e) => setError(e.message))}>
              {t('重新加载', 'Reload')}
            </Button>
          }
        />
      );
    if (
      !boot.person &&
      ![
        'courses', 'problems', 'problem', 'status',
        'questions', 'experiences', 'content', 'mock',
      ].includes(view)
    )
      return (
        <Empty
          title={t('登录后继续学习', 'Sign in to continue')}
          description={t(
            '进度、笔记与老师的反馈会跟随你的账号保存。',
            'Your progress, notes and teacher feedback are saved to your account.',
          )}
          action={
            <Button onClick={() => setLogin(true)}>
              {t('登录 / 注册', 'Sign in / Sign up')}
              <ArrowRight size={15} />
            </Button>
          }
        />
      );
    // Course content is hidden for this account (owner-only mode): no dead course pages.
    if (
      coursesHidden &&
      (courseViews.includes(view) || view === 'lesson')
    )
      return (
        <Empty
          title={t('课程暂未开放', 'Courses are not open yet')}
          description={t(
            '课程正在整理中，可以先去算法题库刷题。',
            "We're still preparing the courses. Meanwhile, practice in the Problem Bank.",
          )}
          action={
            <Button onClick={() => navigate('problems')}>
              {t('进入算法题库', 'Go to Problem Bank')}
              <ArrowRight size={15} />
            </Button>
          }
        />
      );
    switch (view) {
      case 'courses':
        return <CourseList boot={boot} navigate={navigate} login={() => setLogin(true)} />;
      case 'lesson':
        return (
          <LessonReader
            key={params.lesson}
            id={params.lesson || boot.courses[0]?.lessons[0]?.id || ''}
            boot={boot}
            navigate={navigate}
            refresh={refresh}
          />
        );
      case 'problems':
        return (
          <ProblemList
            visit={bankVisit}
            boot={boot}
            navigate={navigate}
            library={params.library}
          />
        );
      case 'mock':
        return (
          <MockOa key={boot.person?.id || 'guest'} boot={boot} params={params} navigate={navigate} />
        );
      case 'status':
        return <JudgeStatus boot={boot} params={params} navigate={navigate} />;
      case 'progress':
        return (
          <MyProgress
            key={boot.person?.id}
            boot={boot}
            navigate={navigate}
            tab={params.tab}
          />
        );
      case 'review-session':
        return <ReviewSession key={boot.person?.id} boot={boot} navigate={navigate} tab={params.tab} />;
      case 'questions':
      case 'experiences':
        return <ContentList key={view} section={view} params={params} navigate={navigate} />;
      case 'content':
        return (
          <ContentDetail
            params={params}
            navigate={navigate}
            problemIds={boot.problems.map((p) => p.id)}
            userId={boot.person?.id ?? null}
            teacher={boot.person?.role === 'teacher'}
          />
        );
      case 'problem':
        return selectedProblem ? (
          <ProblemWorkspace
            key={selectedProblem.id}
            problem={selectedProblem}
            boot={boot}
            navigate={navigate}
            refresh={refreshLite}
            mock={params.mock}
            room={params.room}
            tab={params.tab}
            drill={params.drill}
          />
        ) : (
          <Empty
            title={t('请选择一道题目', 'Choose a problem')}
            action={
              <Button onClick={() => navigate('problems')}>
                {t('进入题库', 'Go to Problems')}
              </Button>
            }
          />
        );
      case 'reviews':
        return <ReviewsView boot={boot} lessonId={params.lesson} />;
      case 'releases':
        return <ReleasesView navigate={navigate} refresh={refresh} />;
      case 'teacher':
        return boot.person?.role === 'teacher' ? (
          <TeacherView
            key={params.tab || 'teacher'}
            boot={boot}
            navigate={navigate}
            refresh={refresh}
          />
        ) : (
          <Empty
            title={t('仅老师可以访问工作台', 'Only teachers can open the dashboard')}
          />
        );
      case 'metrics':
        // The summary endpoint also checks the role; this only avoids a request that would fail.
        return boot.person?.role === 'teacher' ? (
          <OwnerMetrics navigate={navigate} />
        ) : (
          <Empty title={t('仅老师可以查看运营数据', 'Only teachers can view analytics')} />
        );
      case 'account':
        return <AccountView boot={boot} refresh={refresh} />;
      case 'gift':
        return <GiftRedeemPage navigate={navigate} refresh={refresh} />;
      default:
        // Unknown or stale views fall back to the landing problem bank.
        return (
          <ProblemList boot={boot} navigate={navigate} library={params.library} />
        );
    }
  }
  const isBank = view === 'problems';
  const brand = (
    <Link
      className="brand"
      aria-label="CSWork"
      href={languagePath(language, '/')}
      onClick={(e) => {
        if (e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
        e.preventDefault();
        navigate('problems');
      }}
    >
      <span className="brand-mark">
        <Terminal size={21} />
      </span>
      <span>
        cs<span className="brand-light">work</span>
      </span>
    </Link>
  );
  return (
    <SidebarProvider
      open={isBank ? bankMenuOpen : undefined}
      onOpenChange={isBank ? setBankMenuOpen : undefined}
    >
      <CloseMobileNavigation params={params} />
      <AcademyMenu bank={isBank}>
        <SidebarHeader>{brand}</SidebarHeader>
        <SidebarContent>
          {[
            { title: t('刷题练习', 'Practice'), items: practiceNav },
            { title: t('面试准备', 'Interview prep'), items: interviewNav },
          ].map(({ title, items }) => (
            <SidebarGroup key={title}>
              <SidebarGroupLabel>{title}</SidebarGroupLabel>
              <SidebarMenu>
                {items
                  .filter(([, , , key]) => coursesInNav || !courseViews.includes(key))
                  .map(([Icon, zh, en, key]) => (
                    <SidebarMenuItem key={key}>
                      <SidebarMenuButton
                        isActive={
                          navView === key ||
                          (view === 'lesson' && key === 'courses') ||
                          (view === 'problem' &&
                            key === (params.mock ? 'mock' : 'problems'))
                        }
                        render={
                          key.startsWith('/')
                            ? ({ children, ...props }) => (
                                <a {...props} href={key}>
                                  {children}
                                </a>
                              )
                            : undefined
                        }
                        onClick={key.startsWith('/') ? undefined : () => navigate(key)}
                      >
                        <Icon size={18} />
                        <span>{t(zh, en)}</span>
                      </SidebarMenuButton>
                    </SidebarMenuItem>
                  ))}
              </SidebarMenu>
            </SidebarGroup>
          ))}
          {boot.person?.role === 'teacher' && (
            <SidebarGroup>
              <SidebarGroupLabel>{t('教学管理', 'Teaching')}</SidebarGroupLabel>
              <SidebarMenu>
                <SidebarMenuItem>
                  <SidebarMenuButton
                    isActive={view === 'teacher'}
                    onClick={() => navigate('teacher')}
                  >
                    <Inbox size={18} />
                    {t('教师工作台', 'Teacher dashboard')}
                  </SidebarMenuButton>
                </SidebarMenuItem>
                <SidebarMenuItem>
                  <SidebarMenuButton
                    isActive={view === 'metrics'}
                    onClick={() => navigate('metrics')}
                  >
                    <BarChart3 size={18} />
                    {t('运营数据', 'Analytics')}
                  </SidebarMenuButton>
                </SidebarMenuItem>
              </SidebarMenu>
            </SidebarGroup>
          )}
        </SidebarContent>
        {/* Signed out, the top bar's button is the one way in; signed in, this is the account. */}
        {boot.person && (
          <SidebarFooter>
            <button className="profile" onClick={() => navigate('account')}>
              <span className="avatar">{boot.person.name.slice(0, 1) || 'S'}</span>
              <div>
                <strong>{t(boot.person.name, englishMessage(boot.person.name))}</strong>
                <small>
                  {boot.person.role === 'teacher'
                    ? t('老师账号', 'Teacher account')
                    : t('SDE 学员', 'SDE student')}
                </small>
              </div>
              <Settings size={15} />
            </button>
          </SidebarFooter>
        )}
      </AcademyMenu>
      <SidebarInset className="workspace">
        <header className={isBank ? 'topbar practice-topbar' : 'topbar'}>
          {isBank ? (
            <div className="practice-links">
              <BankMenuTrigger />
              {brand}
              <nav aria-label={t('主导航', 'Main navigation')}>
                {bankLinks.map(([, zh, en, key]) => (
                  <a
                    key={key}
                    href={languagePath(language, key === 'problems' ? '/' : '/?view=' + key)}
                    aria-current={key === view ? 'page' : undefined}
                    onClick={(e) => {
                      if (e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
                      e.preventDefault();
                      navigate(key);
                    }}
                  >
                    {key === 'problems' ? t('题库', 'Problems') : t(zh, en)}
                  </a>
                ))}
              </nav>
            </div>
          ) : (
            <div className="flex items-center gap-3">
              <SidebarTrigger />
              <span>{heading}</span>
            </div>
          )}
          <div className="topbar-actions">
            <DailyGoal />
            {/* The site-wide ⌘K palette (components/command-palette.tsx) covers lessons too. */}
            <button
              className="search-shortcut"
              aria-label={t('搜索全站', 'Search CSWork')}
              onClick={() => openCommandPalette()}
            >
              <Search size={15} />
              <span>{t('搜索全站', 'Search CSWork')}</span>
              <PaletteKey />
            </button>
            <label className="locale-select" data-no-convert>
              <Languages size={16} aria-hidden="true" />
              <select
                aria-label="语言 / Language"
                value={language}
                onChange={(event) => {
                  const next = asLanguage(event.target.value);
                  track('language_switch', { locale: next });
                  setLocale(next);
                }}
              >
                {LANGUAGES.map((option) => (
                  <option key={option.value} value={option.value}>
                    {option.label}
                  </option>
                ))}
              </select>
            </label>
            <ThemeToggle />
            <Button
              size="icon"
              variant="ghost"
              aria-label={t(
                `通知，${unread} 条未读`,
                `Notifications, ${unread} unread`,
              )}
              onClick={() =>
                boot.person ? setNotificationOpen(true) : setLogin(true)
              }
              className="notification-button"
            >
              <Bell size={18} />
              {unread > 0 && <i />}
            </Button>
            {!boot.person && (
              <Button onClick={() => setLogin(true)}>
                <span>{t('登录', 'Sign in')}<span className="signup-label">{t(' / 注册', ' / Sign up')}</span></span>
              </Button>
            )}
          </div>
        </header>
        <main
          id="main-content"
          className={
            'page ' + (['lesson', 'problem'].includes(view) ? 'page-wide' : '')
          }
        >
          {error && boot.courses.length > 0 && (
            <p role="alert" className="notice error">
              {t(error, englishMessage(error))}
            </p>
          )}
          {!!params.auth_error && (
            <p className="notice" role="alert">
              {t(
                '第三方登录或账号绑定未完成，请重新尝试。你也可以使用邮箱登录。',
                "Third-party sign-in or account linking didn't finish. Please try again, or sign in with email.",
              )}
            </p>
          )}
          {params.payment === 'success' && boot.person && params.session_id && (
            <CheckoutFeedback sessionId={params.session_id} refresh={refresh} />
          )}
          {params.payment === 'success' && !params.session_id && (
            <p className="notice">
              {t(
                '请在账号的购买记录中查看付款状态。',
                'Check the payment status in your purchase history.',
              )}
              <Button variant="link" onClick={() => navigate('account')}>
                {t('查看订单', 'View orders')}
              </Button>
            </p>
          )}
          {params.payment === 'cancelled' && (
            <p className="notice">
              {t(
                '你已退出结账。需要时可从课程页面或购买记录继续支付。',
                'You left checkout. You can resume payment from the course page or your purchase history at any time.',
              )}
            </p>
          )}
          {!loading && (
            <EnrollmentClaim
              person={boot.person}
              onSuccess={refresh}
              onLogin={() => setLogin(true)}
            />
          )}
          {/* Visitors and crawlers get the introduction; members go straight to the line. */}
          {view === 'problems' &&
            (boot.person ? (
              !params.library && <h1 className="sr-only">{t('算法题库', 'Problem Bank')}</h1>
            ) : (
              <WorkspaceIntro hasTrackTitle={!!params.library && params.library !== 'oa'} />
            ))}
          <Suspense
            fallback={<output className="page-loading">{t('正在加载…', 'Loading…')}</output>}
          >
            {content()}
          </Suspense>
          {view === 'problems' && !params.library && !boot.person && <WorkspaceResources companies={companies} />}
        </main>
        <footer className="flex flex-wrap gap-5 px-6 pb-6 text-xs text-muted-foreground">
          <Link prefetch={false} href="/library" className="underline underline-offset-4">
            {t('公开面试资料', 'Interview resources')}
          </Link>
          {isBank && (
            <Link prefetch={false} href="/almanac" className="underline underline-offset-4">
              {t('面试黄历', 'Interview Almanac')}
            </Link>
          )}
          <Link prefetch={false} href="/mcp" className="underline underline-offset-4">{t('在 AI 编辑器里练题', 'Practice from your AI editor')}</Link>
          <Link prefetch={false} href="/privacy" className="underline underline-offset-4">
            {t('隐私说明', 'Privacy')}
          </Link>
        </footer>
      </SidebarInset>
      <LoginDialog
        open={login}
        close={() => setLogin(false)}
        boot={boot}
        onSuccess={refresh}
      />
      <Dialog open={notificationOpen} onOpenChange={setNotificationOpen}>
        <DialogContent className="wide-dialog">
          <DialogHeader>
            <DialogTitle>{t('你的消息', 'Notifications')}</DialogTitle>
            <DialogDescription>
              {t(
                '作业评审和课程重要更新。',
                'Assignment reviews and important course updates.',
              )}
            </DialogDescription>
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
    </SidebarProvider>
  );
}
// The bank gives the list the full width. The same menu, including role-specific
// entries, is still reachable with the menu button or the sidebar shortcut.
function AcademyMenu({ bank, children }: { bank: boolean; children: ReactNode }) {
  const { open, setOpen, openMobile, setOpenMobile, isMobile } = useSidebar();
  const t = useT();
  if (!bank) return <Sidebar className="academy-sidebar">{children}</Sidebar>;
  return (
    <Sheet
      open={isMobile ? openMobile : open}
      onOpenChange={isMobile ? setOpenMobile : setOpen}
    >
      <SheetContent side="left" className="academy-sidebar practice-drawer" showCloseButton={false}>
        <SheetTitle className="sr-only">{t('网站导航', 'Site navigation')}</SheetTitle>
        <SheetClose
          aria-label={t('关闭菜单', 'Close menu')}
          render={<Button variant="ghost" size="icon" className="absolute top-4 right-3" />}
        >
          <X size={18} />
        </SheetClose>
        {children}
      </SheetContent>
    </Sheet>
  );
}
function BankMenuTrigger() {
  const { isMobile, openMobile, open, toggleSidebar } = useSidebar();
  const t = useT();
  const label = t('全部菜单', 'All sections');
  return (
    <Button
      size="icon"
      variant="ghost"
      aria-label={label}
      title={label}
      aria-haspopup="dialog"
      aria-expanded={isMobile ? openMobile : open}
      onClick={toggleSidebar}
    >
      <Menu size={19} />
    </Button>
  );
}
function CloseMobileNavigation({ params }: { params: Record<string, string> }) {
  const { setOpenMobile } = useSidebar();
  useEffect(() => {
    setOpenMobile(false);
  }, [params, setOpenMobile]);
  return null;
}
