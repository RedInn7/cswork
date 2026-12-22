<!--
   Copyright 2020-2021 the original author or authors.

   Licensed under the General Public License, Version 3.0 (the "License");
   you may not use this file except in compliance with the License.
   You may obtain a copy of the License at

        https://www.gnu.org/licenses/gpl-3.0.en.html
 -->
<!-- CSWork 适配版，2026-12-21，沿用 SDUOJ 题面、样例与提交布局。 -->
<template>
  <div class="detail-oj">
    <Row class="main" :gutter="20">
      <Col :xs="24" :lg="17" class="main-lf">
        <div class="problem-title">
          <h1>{{ codeOf(problem) }} · {{ problem.title }}</h1>
        </div>
        <Card class="box" title="题目描述" dis-hover>
          <Tag slot="extra">{{ quiz ? '单选自测' : '仅阅读' }}</Tag>
          <p v-if="loading" role="status">题面加载中…</p>
          <div v-else-if="loadError" role="alert">
            {{ loadError }} <Button @click="load">重试</Button>
          </div>
          <template v-else-if="detail">
            <form
              v-if="quiz"
              class="oa-selftest"
              @submit.prevent="feedback = gradeQuiz(problem.key, choice)"
            >
              <strong>{{ quiz.question }}</strong>
              <pre v-if="quiz.code">{{ quiz.code }}</pre>
              <label v-for="(option, i) in quiz.options" :key="i">
                <input
                  type="radio"
                  v-model="choice"
                  :value="i"
                  name="choice"
                  @change="feedback = ''"
                />
                {{ option }}
              </label>
              <button type="submit" :disabled="choice === null">
                提交答案
              </button>
              <button
                type="button"
                @click="
                  choice = null;
                  feedback = '';
                "
              >
                重做
              </button>
              <p role="status">{{ feedback }}</p>
            </form>
            <div
              v-else-if="statement"
              class="problem-markdown"
              v-html="statement"
            ></div>
            <p v-else>原题未提供独立题面，可展开下方题解。</p>
            <p class="muted">来源 · OA Master</p>
          </template>
        </Card>
        <Card v-if="detail && !quiz" title="题解" dis-hover class="box">
          <Button v-if="!user || expired" @click="$emit('login')"
            >登录后查看题解</Button
          >
          <template v-else>
            <Button
              :loading="reading"
              :aria-expanded="String(expanded)"
              @click="toggleSolution"
            >
              {{ expanded ? '收起题解' : '查看题解' }}
            </Button>
            <p v-if="solutionError" class="muted" role="alert">
              {{ solutionError }}
            </p>
            <section v-if="expanded && solution" class="problem-markdown">
              <div v-if="explanation" v-html="explanation"></div>
              <p v-else-if="!codes.length">暂无可用题解。</p>
              <details
                v-for="(item, index) in codes"
                :key="index"
                :open="index === 0"
              >
                <summary>
                  {{ labels[item.language] || item.language }} 参考代码
                </summary>
                <pre>{{ item.code }}</pre>
              </details>
            </section>
          </template>
        </Card>
      </Col>
      <Col :xs="24" :lg="7">
        <Card title="题目信息" dis-hover :padding="0" class="box">
          <CellGroup>
            <Cell title="题号" :extra="codeOf(problem)" />
            <Cell
              v-if="detail && detail.companyName"
              title="公司"
              :extra="detail.companyName"
            />
            <Cell title="难度" :extra="difficultyLabel" />
            <Cell
              v-if="problem.tags.length"
              title="专题"
              :extra="problem.tags[0]"
            />
          </CellGroup>
        </Card>
        <Card title="同专题题目" dis-hover :padding="0">
          <button slot="extra" class="back" @click="$emit('back')">
            返回题库
          </button>
          <p v-if="!related.length" class="muted" style="padding: 0 16px">
            暂无同专题题目
          </p>
          <button
            class="related"
            v-for="p in related"
            :key="p.key"
            @click="$emit('open', p.key)"
          >
            <span>{{ codeOf(p) }}</span
            >{{ p.title
            }}<Icon
              v-if="solved.includes(p.key)"
              type="md-checkmark"
              color="green"
            />
          </button>
        </Card>
      </Col>
    </Row>
  </div>
</template>
<script>
import { oaQuiz, gradeQuiz } from '../../../lib/oa-quiz.ts';
import MarkdownIt from 'markdown-it';
import { judgeRequest } from './judge.js';

const md = new MarkdownIt({ html: false, breaks: true }).disable([
  'image',
  'link',
  'autolink',
]);

export default {
  props: {
    problem: { type: Object, required: true },
    user: Object,
    bank: { type: Array, default: () => [] },
    solved: { type: Array, default: () => [] },
  },
  data: () => ({
    choice: null,
    feedback: '',
    detail: null,
    loading: false,
    loadError: '',
    solution: null,
    reading: false,
    solutionError: '',
    expanded: false,
    expired: false,
    labels: {
      python: 'Python',
      java: 'Java',
      cpp: 'C++',
      go: 'Go',
      javascript: 'JavaScript',
      sql: 'SQL',
      pandas: 'Pandas',
    },
  }),
  computed: {
    quiz() {
      return oaQuiz(this.problem.key);
    },
    owner() {
      return this.user?.id;
    },
    path() {
      return 'oa-library/' + encodeURIComponent(this.problem.key);
    },
    difficultyLabel() {
      const levels = { Easy: '简单', Medium: '中等', Hard: '困难' };
      return levels[this.problem.difficulty] || this.problem.difficulty;
    },
    related() {
      return this.bank
        .filter(
          (p) =>
            p.key !== this.problem.key &&
            p.key.startsWith('oa-') &&
            ((this.detail?.companySlug &&
              p.companySlug === this.detail.companySlug) ||
              p.tags.some((t) => t !== 'OA' && this.problem.tags.includes(t))),
        )
        .slice(0, 7);
    },
    statement() {
      return md.render(this.detail?.statement || '');
    },
    explanation() {
      return md.render(
        this.solution?.explanation || this.solution?.explanationEn || '',
      );
    },
    codes() {
      return this.solution?.solutions || [];
    },
  },
  watch: { path: { immediate: true, handler: 'load' }, owner: 'clearSolution' },
  beforeDestroy() {
    this.reader?.abort();
    this.solutionReader?.abort();
  },
  methods: {
    gradeQuiz,
    codeOf(p) {
      return p.code || p.key.toUpperCase();
    },
    clearSolution() {
      this.solutionReader?.abort();
      Object.assign(this, {
        solution: null,
        reading: false,
        solutionError: '',
        expanded: false,
        expired: false,
      });
    },
    async load() {
      this.choice = null;
      this.feedback = '';
      this.reader?.abort();
      this.clearSolution();
      this.reader = new AbortController();
      const { signal } = this.reader;
      this.loading = true;
      this.loadError = '';
      this.detail = null;
      try {
        const detail = await judgeRequest(this.path, signal);
        if (!signal.aborted) this.detail = detail;
      } catch (e) {
        if (!signal.aborted) this.loadError = e.message;
      } finally {
        if (!signal.aborted) this.loading = false;
      }
    },
    async toggleSolution() {
      if (this.reading || !this.user || !this.detail) return;
      if (this.solution) {
        this.expanded = !this.expanded;
        return;
      }
      this.solutionReader = new AbortController();
      const { signal } = this.solutionReader;
      this.reading = true;
      this.solutionError = '';
      try {
        const solution = await judgeRequest(this.path + '/solution', signal);
        if (signal.aborted) return;
        this.solution = solution;
        this.expanded = true;
      } catch (e) {
        if (signal.aborted) return;
        this.expired = e.status === 401;
        this.solutionError = e.message;
      } finally {
        if (!signal.aborted) this.reading = false;
      }
    },
  },
};
</script>
<style scoped>
.problem-title {
  text-align: center;
  margin: 8px 0 18px;
  justify-content: center;
}
.related {
  width: 100%;
  border: none;
  text-align: left;
  background: #fff;
  cursor: pointer;
  display: flex;
  align-items: center;
  color: #343c48;
  gap: 12px;
  padding: 11px 16px;
  border-bottom: 1px solid #eee;
  font-size: 13px;
}
.related:hover {
  background: #fafafa;
  color: #9e0a11;
}
.related span {
  color: #727d88;
  min-width: 55px;
  max-width: 43%;
  overflow-wrap: anywhere;
}
.problem-title h1 {
  overflow-wrap: anywhere;
  font-size: 21px;
  line-height: 1.4;
  color: #17233d;
}

.detail-oj button.back {
  border: none;
  background: transparent;
  color: #2566bc;
  cursor: pointer;
}
.box {
  margin-bottom: 16px;
  min-width: 0;
}
.muted {
  color: #657184;
  font-size: 13px;
  margin-top: 12px;
}
.problem-markdown {
  margin-top: 12px;
  font-size: 15px;
  line-height: 1.85;
  color: #303b51;
  overflow-wrap: anywhere;
}
.detail-oj pre {
  background: #f6f8fb;
  white-space: pre-wrap;
  overflow-wrap: anywhere;
  border-radius: 4px;
  padding: 10px;
  margin-top: 6px;
}
details {
  margin-top: 10px;
}
summary {
  cursor: pointer;
}
</style>
<style>
.detail-oj .problem-markdown p {
  margin-bottom: 8px;
}
.detail-oj .problem-markdown ul,
.detail-oj .problem-markdown ol {
  padding-left: 22px;
}
.detail-oj .problem-markdown code {
  background: #eef2f7;
  padding: 2px 4px;
  border-radius: 3px;
}
.detail-oj .problem-markdown table {
  display: block;
  overflow: auto;
}
</style>
