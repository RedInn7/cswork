'use client';
import { Suspense, type ReactNode, useEffect } from 'react';
import {
  BarChart3,
  Bell,
  Languages,
  Menu,
  X,
  Terminal,
  Search,
  Settings,
  Inbox,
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
import {
  Sheet,
  SheetClose,
  SheetContent,
  SheetTitle,
} from '@/components/ui/sheet';
import {
  Dialog,
  DialogContent,
  DialogHeader,
  DialogTitle,
  DialogDescription,
} from '@/components/ui/dialog';
import { openCommandPalette, PaletteKey } from './command-palette';
import { languagePath } from '@/lib/language';
import { asLanguage, LANGUAGES, setLocale, useT } from '@/lib/i18n';
import { track } from '@/lib/analytics';
import { englishMessage } from '@/lib/messages-en';
import { WorkspaceIntro, WorkspaceResources } from './workspace-intro';
import { LoginDialog } from './account';
import Link from 'next/link';
import { CheckoutFeedback } from './checkout-feedback';
import { EnrollmentClaim } from './enrollment';
import { NotificationsPane } from './lms-notifications';
import { ThemeToggle } from './theme-toggle';
import { DailyGoal } from './daily-goal';
import '@/app/lms.css';
import '@/app/practice-nav.css';
import { courseViews, useWorkspace, nav, practiceNav, interviewNav } from './use-workspace';
type NavItem = [LucideIcon, string, string, string];
const bankLinks = nav.filter(([, , , key]) =>
  ['problems', 'mock', 'questions', 'experiences'].includes(key),
);
export function Academy({ companies }: { companies: string[] }) {
  const {
    t,
    params,
    boot,
    coursesInNav,
    heading,
    language,
    locale,
    login,
    setLogin,
    navigate,
    notificationOpen,
    setNotificationOpen,
    refresh,
    setBankMenuOpen,
    bankMenuOpen,
    unread,
    view,
    navView,
    loading,
    error,
    content,
  } = useWorkspace();
  const isBank = view === 'problems' || view === 'mock';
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
                  .filter(
                    ([, , , key]) => coursesInNav || !courseViews.includes(key),
                  )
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
                        onClick={
                          key.startsWith('/') ? undefined : () => navigate(key)
                        }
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
              <span className="avatar">
                {boot.person.name.slice(0, 1) || 'S'}
              </span>
              <div>
                <strong>
                  {t(boot.person.name, englishMessage(boot.person.name))}
                </strong>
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
                    href={languagePath(
                      language,
                      key === 'problems' ? '/' : '/?view=' + key,
                    )}
                    aria-current={key === view ? 'page' : undefined}
                    onClick={(e) => {
                      if (e.metaKey || e.ctrlKey || e.shiftKey || e.altKey)
                        return;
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
                <span>
                  {t('登录', 'Sign in')}
                  <span className="signup-label">
                    {t(' / 注册', ' / Sign up')}
                  </span>
                </span>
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
              !params.library && (
                <h1 className="sr-only">{t('算法题库', 'Problem Bank')}</h1>
              )
            ) : (
              <WorkspaceIntro
                hasTrackTitle={!!params.library && params.library !== 'oa'}
              />
            ))}
          <Suspense
            fallback={
              <output className="page-loading">
                {t('正在加载…', 'Loading…')}
              </output>
            }
          >
            {content()}
          </Suspense>
          {view === 'problems' && !params.library && !boot.person && (
            <WorkspaceResources companies={companies} />
          )}
        </main>
        <footer className="flex flex-wrap gap-5 px-6 pb-6 text-xs text-muted-foreground">
          <Link
            prefetch={false}
            href="/library"
            className="underline underline-offset-4"
          >
            {t('公开面试资料', 'Interview resources')}
          </Link>
          {view === 'problems' && (
            <Link
              prefetch={false}
              href="/almanac"
              className="underline underline-offset-4"
            >
              {t('面试黄历', 'Interview Almanac')}
            </Link>
          )}
          <Link
            prefetch={false}
            href="/mcp"
            className="underline underline-offset-4"
          >
            {t('在 AI 编辑器里练题', 'Practice from your AI editor')}
          </Link>
          <Link
            prefetch={false}
            href="/privacy"
            className="underline underline-offset-4"
          >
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
function AcademyMenu({
  bank,
  children,
}: {
  bank: boolean;
  children: ReactNode;
}) {
  const { open, setOpen, openMobile, setOpenMobile, isMobile } = useSidebar();
  const t = useT();
  if (!bank) return <Sidebar className="academy-sidebar">{children}</Sidebar>;
  return (
    <Sheet
      open={isMobile ? openMobile : open}
      onOpenChange={isMobile ? setOpenMobile : setOpen}
    >
      <SheetContent
        side="left"
        className="academy-sidebar practice-drawer"
        showCloseButton={false}
      >
        <SheetTitle className="sr-only">
          {t('网站导航', 'Site navigation')}
        </SheetTitle>
        <SheetClose
          aria-label={t('关闭菜单', 'Close menu')}
          render={
            <Button
              variant="ghost"
              size="icon"
              className="absolute top-4 right-3"
            />
          }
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
