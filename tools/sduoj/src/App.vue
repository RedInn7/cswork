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
          <a class="logo" href="#/problem" aria-label="CSWork 题库">CSWORK</a>
          <MenuItem name="home">首页</MenuItem>
          <MenuItem name="problem">题库</MenuItem>
          <MenuItem class="optional-link" name="contest">模拟笔试</MenuItem>
          <MenuItem name="submission">提交记录</MenuItem>
          <div class="navbar-user">
            <a v-if="user" href="/?view=account">{{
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
        >暂时无法同步账号和提交记录。<a @click="refresh">重试</a></Alert
      >
      <ProblemListView
        v-show="page === 'problem' && !selected"
        :bank="bank"
        :solved="solved"
        @open="open"
      />
      <ProblemDetailView
        ref="detail"
        :bank="bank"
        :solved="solved"
        @open="open"
        v-if="selected"
        :key="selected.id"
        :problem="selected"
        :user="user"
        @back="navigate('problem')"
        @login="login"
        @submitted="refresh"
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
      CSWork · <a href="https://github.com/SDUOJ/sduoj-web">SDUOJ 前端</a> ·
      <a href="https://github.com/RedInn7/cswork/tree/main/tools/sduoj"
        >源码与许可</a
      >
    </footer>
  </div>
</template>
<script>
import ProblemListView from './ProblemListView.vue';
import ProblemDetailView from './ProblemDetailView.vue';
import Records from './Records.vue';
import { loadHistory } from './history.js';
import bank from './bank.json';
import { createAuthClient } from 'better-auth/client';
const auth = createAuthClient();
export default {
  components: { ProblemListView, ProblemDetailView, Records },
  data: () => ({
    bank: Object.freeze(bank),
    page: 'problem',
    selected: null,
    user: null,
    records: [],
    solved: [],
    failed: false,
    seq: 0,
    signing: false,
  }),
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
      this.page = route === 'submission' ? 'submission' : 'problem';
      this.selected =
        route === 'problem' ? bank.find((p) => String(p.id) === id) : null;
      window.scrollTo(0, 0);
    },
    navigate(page) {
      if (page === 'home' || page === 'contest') {
        location.assign(page === 'home' ? '/' : '/?view=mock');
        return;
      }
      location.hash = '/' + page;
    },
    open(id) {
      this.navigate('problem/' + id);
    },
    async login() {
      if (this.signing) return;
      this.$refs.detail?.persist();
      this.signing = true;
      const path = location.pathname;
      const target = this.selected
        ? '#/problem/' + this.selected.id
        : '#/' + this.page;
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
        if (n === this.seq)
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
