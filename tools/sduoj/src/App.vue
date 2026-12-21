<!-- Adapted from SDUOJ/sduoj-web App.vue and NavBar.vue, copyright 2020–2021 the original authors. GPL-3.0. -->
<template>
  <div class="layout">
    <header class="header fixed">
      <div class="container">
        <Menu
          mode="horizontal"
          theme="light"
          :active-name="page"
          @on-select="navigate"
        >
          <a class="logo" href="#/home" aria-label="CSWork 首页">CSWORK</a>
          <MenuItem class="optional-link" name="home">首页</MenuItem>
          <MenuItem name="problem">题库</MenuItem>
          <MenuItem name="sql">SQL 专项</MenuItem>
          <MenuItem name="submission">提交记录</MenuItem>
          <div class="navbar-user">
            <a v-if="user" href="#/account">{{ user.name || '我的账号' }}</a>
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
        >暂时无法同步账号和提交记录。<a @click="refresh">重试</a></Alert
      >
      <Card v-if="page === 'home'" dis-hover>
        <h2 slot="title">今日练习</h2>
        <a slot="extra" href="#/problem">全部题目</a>
        <p v-for="p in daily" :key="p.id" class="daily-row">
          <a :href="'#/problem/' + p.id">{{ p.id }}. {{ p.title }}</a>
          <span>{{ solved.includes(p.id) ? '已通过' : p.tags[0] }}</span>
        </p>
      </Card>
      <Card v-if="page === 'account'" dis-hover>
        <h2 slot="title">{{ user ? user.name : '我的账号' }}</h2>
        <template v-if="user">
          <p>算法题已通过 {{ solved.length }} / {{ bank.length }}</p>
          <p class="daily-row">
            <a href="#/submission">查看提交记录</a
            ><Button @click="logout">退出登录</Button>
          </p>
        </template>
        <Button v-else @click="login">使用 Google 登录</Button>
      </Card>
      <Alert v-if="page === 'sql' && sqlError" type="warning"
        >暂时无法加载 SQL 专项。<a @click="fetchSql">重试</a></Alert
      >
      <p v-else-if="page === 'sql' && !sqlReady">正在加载 SQL 专项…</p>
      <keep-alive>
        <SqlTrack
          v-if="page === 'sql' && sqlReady && !selected"
          :problems="sqlProblems"
          :user="user"
        />
      </keep-alive>
      <keep-alive
        ><ProblemListView
          v-if="page === 'problem' && !selected"
          :bank="bank"
          :solved="solved"
          @open="open"
        />
      </keep-alive>
      <ProblemDetailView
        ref="detail"
        :bank="page === 'sql' ? sqlProblems : bank"
        :solved="page === 'sql' ? sqlSolved : solved"
        @open="open"
        v-if="selected"
        :key="selected.key || selected.id"
        :problem="selected"
        :user="user"
        @back="navigate(page)"
        @login="login"
        @submitted="submitted"
      />
      <Records
        v-if="page === 'submission'"
        :bank="bank.concat(sqlProblems)"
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
import ProblemListView from './ProblemListView.vue';
import ProblemDetailView from './ProblemDetailView.vue';
import SqlTrack from './SqlTrack.vue';
import { loadSql } from './sql.js';
import Records from './Records.vue';
import { loadHistory } from './history.js';
import bank from './bank.json';
import { createAuthClient } from 'better-auth/client';
const auth = createAuthClient();
export default {
  components: { ProblemListView, ProblemDetailView, SqlTrack, Records },
  data: () => ({
    bank: Object.freeze(bank),
    page: 'problem',
    requestedId: '',
    sqlReady: false,
    sqlError: false,
    sqlProblems: [],
    sqlSeq: 0,
    user: null,
    records: [],
    solved: [],
    failed: false,
    seq: 0,
    signing: false,
  }),
  computed: {
    selected() {
      if (this.page === 'sql')
        return this.sqlProblems.find((p) => p.key === this.requestedId);
      if (this.page === 'problem')
        return bank.find((p) => String(p.id) === this.requestedId);
      return null;
    },
    sqlSolved() {
      return this.sqlProblems.filter((p) => p.solved).map((p) => p.key);
    },
    daily() {
      const day = Math.floor(Date.now() / 86400000);
      return ['Easy', 'Medium', 'Hard'].map((level) => {
        const pool = bank.filter((p) => p.difficulty === level);
        return pool[day % pool.length];
      });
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
    sync() {
      const [, route, id] = location.hash.split('/');
      this.page = ['home', 'account', 'submission', 'sql', 'problem'].includes(
        route,
      )
        ? route
        : 'problem';
      this.requestedId = (this.page === 'sql' ? /^sql-\d+$/ : /^\d+$/).test(id)
        ? id
        : '';
      if (['sql', 'submission'].includes(this.page) && !this.sqlReady)
        this.fetchSql();
      window.scrollTo(0, 0);
    },
    async fetchSql() {
      const seq = ++this.sqlSeq;
      this.sqlError = false;
      try {
        const problems = await loadSql();
        if (seq === this.sqlSeq) {
          this.sqlProblems = problems;
          this.sqlReady = true;
        }
      } catch {
        if (seq === this.sqlSeq) this.sqlError = true;
      }
    },
    submitted() {
      this.refresh();
      if (this.page === 'sql') this.fetchSql();
    },
    async logout() {
      try {
        const { error } = await auth.signOut();
        if (error) throw error;
        location.reload();
      } catch {
        this.$Message.error('退出失败，请重试。');
      }
    },
    navigate(page) {
      location.hash = '/' + page;
    },
    open(id) {
      this.navigate(
        /^sql-\d+$/.test(id)
          ? 'sql/' + id
          : 'problem/' + String(id).replace(/^lc-/, ''),
      );
    },
    async login() {
      if (this.signing) return;
      this.$refs.detail?.persist();
      this.signing = true;
      const path = location.pathname;
      const target =
        '#/' + this.page + (this.requestedId ? '/' + this.requestedId : '');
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
        const { user, records, solved } = await loadHistory();
        if (n !== this.seq) return;
        if (
          this.user?.id !== user?.id &&
          (this.sqlReady || this.page === 'sql' || this.page === 'submission')
        )
          this.fetchSql();
        Object.assign(this, { user, records, solved, failed: false });
      } catch {
        if (n === this.seq)
          Object.assign(this, {
            user: null,
            records: [],
            solved: [],
            failed: true,
          });
      }
    },
  },
};
</script>
