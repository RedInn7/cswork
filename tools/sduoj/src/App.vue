<!-- Adapted from SDUOJ/sduoj-web App.vue and NavBar.vue, copyright 2020–2021 the original authors. GPL-3.0. -->
<template>
  <div class="layout">
    <header class="header fixed">
      <div class="container">
        <Menu
          mode="horizontal"
          theme="light"
          :active-name="active"
          @on-select="navigate"
        >
          <a class="logo" href="#/home" aria-label="CSWork 首页">CSWORK</a>
          <MenuItem class="optional-link" name="home">首页</MenuItem>
          <MenuItem name="problem">题库</MenuItem>
          <MenuItem name="sql">SQL 专项</MenuItem>
          <MenuItem name="submission">提交记录</MenuItem>
          <MenuItem name="more">更多</MenuItem>
          <div class="navbar-user">
            <a v-if="user" href="/sduoj/work?view=account">{{
              user.name || '我的账号'
            }}</a>
            <button
              v-else
              class="google"
              aria-label="使用 Google 登录"
              @click="login"
              :disabled="signing"
            >
              <img :src="'/auth/google-g.png'" width="18" alt="" />{{
                signing ? '登录中…' : '使用 Google 登录'
              }}
            </button>
          </div>
        </Menu>
      </div>
    </header>
    <main class="container">
      <Alert v-if="failed" type="warning"
        >题库或学习进度加载失败。<a @click="refresh">重试</a></Alert
      >
      <TrackNav v-if="page === 'home'" :counts="{}" />
      <Card v-if="page === 'home'" dis-hover>
        <h2 slot="title">每日一题</h2>
        <a slot="extra" href="#/problem">全部题目</a>
        <p v-for="p in daily" :key="p.id" class="daily-row">
          <a :href="questionLink(p)">{{ p.title }}</a>
          <span>{{ solved.includes(p.key) ? '已通过' : p.tags[0] }}</span>
        </p>
      </Card>
      <Card
        v-if="page === 'home' || page === 'more'"
        class="directory"
        dis-hover
      >
        <h2 slot="title">练习与学习</h2>
        <nav>
          <a
            v-for="link in links"
            :key="link[0]"
            :href="'/sduoj/work?view=' + link[0]"
            >{{ link[1] }}</a
          ><a href="/almanac">面试黄历</a><a href="/playground">代码演练</a
          ><a href="/daily">每日练习日历</a><a href="/topics">算法专题</a
          ><a href="/leaderboard">排行榜</a><a href="/library">公开面试资料</a
          ><a href="/judge-environment">评测环境</a><a href="/mcp">MCP 接入</a
          ><a href="/privacy">隐私说明</a>
        </nav>
      </Card>
      <p v-if="!ready && !failed">正在加载题库…</p>
      <ProblemListView
        v-if="ready && listing && !requestedId"
        :key="visit"
        @category="active = $event === 'sql' ? 'sql' : 'problem'"
        :bank="bank"
        :solved="solved"
        :filters="filters"
        :sql="page === 'sql'"
      />
      <Alert v-if="ready && requestedId && !selected" type="warning"
        >该题暂不可用。<a href="#/problem">返回题库</a></Alert
      >
      <ProblemDetailView
        v-if="selected && selected.judgeAvailable === false"
        :key="selected.key"
        :bank="oa"
        :solved="solved"
        :problem="selected"
        :user="user"
        @login="login"
        @open="open"
        @back="back"
      />
      <Records
        v-if="page === 'submission'"
        :bank="bank"
        :user="user"
        :records="records"
        @login="login"
        @open="open"
      />
    </main>
    <footer>
      CSWork ·
      <a
        target="_blank"
        rel="noopener"
        href="https://github.com/SDUOJ/sduoj-web"
        >SDUOJ 前端</a
      >
      ·
      <a
        target="_blank"
        rel="noopener"
        href="https://github.com/RedInn7/cswork/tree/main/tools/sduoj"
        >源码与许可</a
      >
    </footer>
  </div>
</template>
<script>
import TrackNav from './TrackNav.vue';
import ProblemListView from './ProblemListView.vue';
import ProblemDetailView from './ProblemDetailView.vue';
import { buildCatalog } from './catalog.js';
import { questionLink } from './links.js';
import Records from './Records.vue';
import { loadHistory } from './history.js';

import { createAuthClient } from 'better-auth/client';
const auth = createAuthClient();
export default {
  components: { TrackNav, ProblemListView, ProblemDetailView, Records },
  data: () => ({
    bank: [],
    showCourses: false,
    ready: false,
    filters: '',
    visit: 0,
    active: 'problem',
    dayId: null,
    page: 'problem',
    requestedId: '',
    user: null,
    records: [],
    solved: [],
    failed: false,
    seq: 0,
    signing: false,
  }),
  computed: {
    listing() {
      return this.page === 'sql' || this.page === 'problem';
    },
    selected() {
      return (
        this.requestedId && this.bank.find((p) => p.key === this.requestedId)
      );
    },
    oa() {
      return this.bank.filter((p) => p.groups.includes('oa'));
    },
    daily() {
      return this.bank.filter((p) => p.key === this.dayId);
    },
    links() {
      const items = [
        ['problems', '专题训练'],
        ['mock', '模拟 OA'],
        ['status', '评测状态'],
        ['progress', '我的进度'],
        ['review-session', '今日复习'],
        ['questions', '面试题'],
        ['experiences', '面经'],
        ['account', '账号设置'],
      ];
      if (this.showCourses)
        items.push(
          ['courses', '我的课程'],
          ['reviews', '代码评审'],
          ['releases', '课程更新'],
        );
      if (this.user?.role === 'teacher')
        items.push(['teacher', '教师工作台'], ['metrics', '运营数据']);
      return items;
    },
  },
  mounted() {
    if (new URLSearchParams(location.search).has('auth_error')) {
      this.$Message.error('登录未完成，请重试。');
      history.replaceState(null, '', location.pathname + location.hash);
    }
    this.sync();
    this.refresh();
    window.addEventListener('hashchange', this.sync);
    window.addEventListener('focus', this.refresh);
  },
  methods: {
    questionLink,
    sync() {
      const [path, q = ''] = location.hash.split('?');
      const [, route, id] = path.split('/');
      if (route === 'account') {
        location.replace('/sduoj/work?view=account');
        return;
      }
      this.page = ['sql', 'home', 'more', 'submission'].includes(route)
        ? route
        : 'problem';
      this.visit++;
      this.filters = route === 'sql' ? 'group=sql' : q;
      this.active =
        this.page === 'problem' &&
        new URLSearchParams(this.filters).get('group') === 'sql'
          ? 'sql'
          : this.page;
      this.requestedId =
        this.listing && /^[a-z0-9_.-]+$/i.test(id || '')
          ? /^\d+$/.test(id)
            ? 'lc-' + id
            : id
          : '';
      if (this.ready) this.routeProblem();
      window.scrollTo(0, 0);
    },
    routeProblem() {
      if (this.selected && this.selected.judgeAvailable !== false)
        location.replace(questionLink(this.selected, this.returnHash()));
    },
    returnHash() {
      return '#/problem' + (this.filters ? '?' + this.filters : '');
    },
    back() {
      location.hash = this.returnHash();
    },
    navigate(page) {
      location.hash = '/' + page;
    },
    open(key) {
      const problem = this.bank.find((p) => p.key === key);
      if (problem)
        location.assign(
          questionLink(problem, this.listing ? this.returnHash() : '#/problem'),
        );
    },
    async login() {
      if (this.signing) return;

      this.signing = true;
      const path = location.pathname;
      const target = location.hash.startsWith('#/')
        ? location.hash
        : '#/problem';
      try {
        const { error } = await auth.signIn.social({
          provider: 'google',
          callbackURL: path + target,
          errorCallbackURL: path + '?auth_error=1' + target,
        });
        if (error) throw error;
      } catch {
        this.signing = false;
        this.$Message.error('Google 登录暂时不可用，请稍后重试。');
      }
    },
    async refresh() {
      const n = ++this.seq;
      try {
        const { user, records, solved, problems, daily, showCourses } =
          await loadHistory();
        if (n !== this.seq) return;
        const bank = Object.freeze(
          buildCatalog(problems).sort((a, b) =>
            typeof a.id === 'number'
              ? typeof b.id === 'number'
                ? a.id - b.id
                : -1
              : typeof b.id === 'number'
                ? 1
                : 0,
          ),
        );
        Object.assign(this, {
          user,
          records,
          solved,
          bank,
          showCourses,
          dayId: daily,
          ready: true,
          failed: false,
        });
        this.routeProblem();
      } catch {
        if (n === this.seq)
          Object.assign(this, {
            user: null,
            records: [],
            solved: [],
            bank: [],
            ready: false,
            failed: true,
          });
      }
    },
  },
};
</script>
