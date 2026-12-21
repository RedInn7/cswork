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
          <h1>
            <strong v-if="track">{{ codeOf(problem) }}</strong>
            <ProblemCode v-else :problemCode="codeOf(problem)" /> :
            {{ problem.title }}
          </h1>
        </div>
        <Card class="box" title="题目描述" dis-hover>
          <div v-if="detail" class="problem-markdown">
            <div v-html="statement"></div>
            <template v-if="codingMode === 'acm'">
              <h4>输入格式</h4>
              <p>{{ detail.input }}</p>
              <h4>输出格式</h4>
              <div v-if="track" v-html="outputFormat"></div>
              <p v-else>{{ detail.output }}</p>
            </template>
            <p v-if="detail.sourceStatement" class="muted">
              {{ detail.sourceStatement.attribution }}
            </p>
          </div>
          <p v-else-if="loading">题面加载中…</p>
          <div v-else>
            <p v-if="problem.reason">{{ problem.reason }}</p>
            <p class="muted">
              {{ loadError || '登录后可查看完整题面、运行代码和提交评测。' }}
            </p>
            <Button v-if="loadError && !expired" @click="load">重新加载</Button>
          </div>
        </Card>
        <Card
          class="box"
          :title="'样例 ' + (i + 1)"
          dis-hover
          v-for="(sample, i) in samples"
          :key="i"
        >
          <div
            class="problem-example"
            v-for="field in ['input', 'expectedOutput']"
            :key="field"
          >
            <strong>{{ field === 'input' ? '输入' : '输出' }}</strong>
            <button class="copy" @click="copy(sample[field])">
              <Icon type="ios-copy-outline" size="16" /> 复制
            </button>
            <pre>{{ sample[field] }}</pre>
          </div>
        </Card>

        <Card class="box" dis-hover :padding="0">
          <div slot="title" class="editor-head">
            <strong>代码编辑器</strong>
            <select
              v-if="modes.length > 1"
              aria-label="提交模式"
              :value="codingMode"
              :disabled="busy"
              @change="switchMode($event.target.value)"
            >
              <option v-for="m in modes" :key="m" :value="m">
                {{ m === 'acm' ? '标准输入输出' : '函数模式' }}
              </option>
            </select>
            <select
              aria-label="编程语言"
              :value="language"
              :disabled="busy"
              @change="changeLanguage($event.target.value)"
            >
              <option v-for="lang in available" :key="lang" :value="lang">
                {{ labels[lang] || lang }}
              </option>
            </select>
          </div>
          <div ref="editor" class="code-body"></div>
          <div class="actions">
            <span>{{ saveHint }}</span>
            <Button
              v-if="!detail"
              :disabled="loading"
              @click="expired || !user ? $emit('login') : load()"
              >{{ expired || !user ? '登录后提交' : '重新加载' }}</Button
            >
            <template v-else>
              <Button icon="md-play" :disabled="blocked" @click="submit('run')"
                >运行样例</Button
              >
              <Button
                type="primary"
                :loading="busy"
                :disabled="blocked"
                @click="submit('judge')"
                >提交评测</Button
              >
            </template>
          </div>
        </Card>
        <p v-if="detail && detail.judgeAvailable === false" class="muted">
          评测服务暂不可用。
        </p>
        <Alert v-if="error" type="error"
          >{{ error }}
          <button v-if="expired" @click="$emit('login')">重新登录</button
          ><button v-else-if="receipt" @click="resume()">
            查询结果
          </button></Alert
        >
        <Card
          v-if="result"
          class="box"
          dis-hover
          :title="result.mode === 'run' ? '样例运行' : '评测结果'"
          aria-live="polite"
        >
          <div slot="extra" :class="{ pass: passed, fail: !passed && !busy }">
            {{ verdicts[result.status] || result.status }}
          </div>
          <span v-if="result.total"
            >通过 {{ result.passed }} / {{ result.total }} &nbsp;</span
          >
          <span v-if="result.runtimeMs != null"
            >{{ result.runtimeMs }} ms &nbsp;</span
          >
          <span v-if="result.memoryKb != null">{{ result.memoryKb }} KB</span>
          <pre v-if="result.compileOutput || result.message">{{
            result.compileOutput || result.message
          }}</pre>
          <details v-for="(test, i) in tests" :key="i" :open="i === 0">
            <summary>
              测试点 {{ test.ordinal || i + 1 }} ·
              {{ verdicts[test.status] || test.status }}
            </summary>
            <template v-for="field in outputFields">
              <pre
                v-if="test[field[0]] != null && test[field[0]] !== ''"
                :key="field[0]"
                >{{ field[1] }}　{{ test[field[0]] }}</pre>
            </template>
          </details>
        </Card>
      </Col>
      <Col :xs="24" :lg="7">
        <Card title="题目信息" dis-hover :padding="0" class="box">
          <CellGroup>
            <Cell title="题号" :extra="codeOf(problem)" />
            <Cell title="难度" :extra="difficultyLabel" />
            <Cell v-if="detail" title="时间限制" :extra="limit + ' 秒'" />
            <Cell
              v-if="detail"
              title="内存限制"
              :extra="detail.memoryLimit / 1024 + ' MB'"
            />
            <Cell title="专题" :extra="problem.tags[0]" />
          </CellGroup>
        </Card>
        <Card title="同专题题目" dis-hover :padding="0">
          <a slot="extra" :href="track ? '#/sql' : '#/problem'">返回题库</a>
          <a
            class="related"
            v-for="p in related"
            :key="p.key || p.id"
            :href="track ? '#/sql/' + p.key : '#/problem/' + p.id"
            ><span>{{ codeOf(p) }}</span
            >{{ p.title
            }}<Icon
              v-if="solved.includes(track ? p.key : p.id)"
              type="md-checkmark"
              color="green"
          /></a>
        </Card>
      </Col>
    </Row>
  </div>
</template>
<script>
import CodeMirror from 'codemirror';
import 'codemirror/lib/codemirror.css';
import 'codemirror/mode/python/python';
import 'codemirror/mode/clike/clike';
import 'codemirror/mode/go/go';
import 'codemirror/mode/sql/sql';
import MarkdownIt from 'markdown-it';
import ProblemCode from './ProblemCode.vue';
import { judgeRequest, pending, verdicts } from './judge.js';

const md = new MarkdownIt({ html: false, breaks: true }).disable([
  'image',
  'link',
  'autolink',
]);
const trackOf = (key) =>
  key?.startsWith('sql-') ? 'sql' : key?.startsWith('pd-') ? 'pandas' : null;
const syntax = {
  python: 'python',
  cpp: 'text/x-c++src',
  go: 'go',
  java: 'text/x-java',
  sql: 'text/x-sqlite',
  pandas: 'python',
};
const starters = {
  sql: '-- 使用 SQLite 方言编写查询\nSELECT 1;\n',
  pandas:
    "import pandas as pd\n\n\ndef solve(tables: dict[str, pd.DataFrame]) -> pd.DataFrame:\n    # tables['表名'] 是对应的数据表\n    return pd.DataFrame()\n",
  python:
    'import sys\n\ndef solve():\n    data = sys.stdin.read().split()\n    \n\nsolve()\n',
  cpp: '#include <bits/stdc++.h>\nusing namespace std;\n\nint main() {\n    \n    return 0;\n}\n',
  java: 'import java.util.*;\n\npublic class Main {\n    public static void main(String[] args) {\n        \n    }\n}\n',
  go: 'package main\n\nimport "fmt"\n\nfunc main() {\n    \n}\n',
};
export default {
  components: { ProblemCode },
  props: {
    bank: Array,
    solved: Array,
    problem: { type: Object, required: true },
    user: Object,
  },
  data: () => ({
    language: 'python',
    codingMode: 'acm',
    detail: null,
    busy: false,
    loading: false,
    loadError: '',
    error: '',
    expired: false,
    labels: {
      python: 'Python 3',
      cpp: 'C++',
      java: 'Java',
      go: 'Go',
      sql: 'SQL (SQLite)',
      pandas: 'Pandas (Python)',
    },
    saveHint: '',
    result: null,
    receipt: null,
    verdicts,
    outputFields: [
      ['stdin', '输入'],
      ['expected', '预期'],
      ['stdout', '输出'],
      ['stderr', '错误'],
    ],
  }),
  computed: {
    related() {
      return this.bank
        .filter(
          (p) =>
            (p.key || 'lc-' + p.id) !== this.key &&
            Boolean(trackOf(p.key)) === Boolean(this.track) &&
            p.tags[0] === this.problem.tags[0],
        )
        .slice(0, 7);
    },
    key() {
      return this.problem.key || 'lc-' + this.problem.id;
    },
    difficultyLabel() {
      const levels = { Easy: '简单', Medium: '中等', Hard: '困难' };
      return levels[this.problem.difficulty] || this.problem.difficulty;
    },
    track() {
      return trackOf(this.key);
    },
    outputFormat() {
      return md.render(this.detail?.output || '');
    },
    owner() {
      return this.user?.id || 'guest';
    },
    modes() {
      return this.detail?.codingModes || ['acm'];
    },
    available() {
      const defaults = this.track
        ? [this.track]
        : ['python', 'cpp', 'go', 'java'];
      return (this.detail?.languages || defaults).filter(
        (x) => this.codingMode === 'acm' || this.detail?.leetcodeTemplates?.[x],
      );
    },
    limit() {
      return this.detail?.timeLimits?.[this.language] ?? this.detail?.timeLimit;
    },
    statement() {
      const s = this.detail?.sourceStatement;
      return md.render(
        s?.descriptionZh || s?.descriptionEn || this.detail?.description || '',
      );
    },
    samples() {
      if (!this.detail) return this.problem.samples || [];
      if (this.codingMode === 'leetcode') return this.problem.samples || [];
      return this.detail.samples?.length
        ? this.detail.samples
        : [
            {
              input: this.detail.sampleIn,
              expectedOutput: this.detail.sampleOut,
            },
          ];
    },
    passed() {
      return ['accepted', 'finished', 'completed', 'executed'].includes(
        this.result?.status,
      );
    },
    tests() {
      return this.result?.firstFailure
        ? [this.result.firstFailure]
        : (this.result?.cases || []).filter((t) => !t.hidden);
    },
    blocked() {
      return (
        this.busy ||
        this.detail?.judgeAvailable === false ||
        !this.available.length
      );
    },
  },
  watch: {
    key() {
      this.guestDraft = null;
      this.load();
    },
    owner(next, prev) {
      if (
        prev === 'guest' &&
        next !== 'guest' &&
        this.cm &&
        this.cm.getValue() !== starters[this.language]
      ) {
        this.guestDraft = { code: this.cm.getValue(), language: this.language };
      } else this.guestDraft = null;
      this.load();
    },
  },
  mounted() {
    this.cm = CodeMirror(this.$refs.editor, {
      lineNumbers: true,
      indentUnit: 4,
      tabSize: 4,
      indentWithTabs: false,
      lineWrapping: true,
      extraKeys: {
        Tab: (cm) =>
          cm.somethingSelected()
            ? cm.indentSelection('add')
            : cm.replaceSelection('    '),
      },
    });
    this.cm.on('change', (_, e) => {
      if (e.origin !== 'setValue') this.save();
    });
    this.load();
    window.addEventListener('pagehide', this.persist);
  },
  beforeDestroy() {
    window.removeEventListener('pagehide', this.persist);
    this.controller?.abort();
    clearTimeout(this.saveTimer);
    this.persist();
  },
  methods: {
    codeOf(p) {
      return p.code || p.key?.toUpperCase() || 'LC-' + p.id;
    },
    persist() {
      if (!this.dirty || !this.draftKey) return;
      try {
        localStorage.setItem(this.draftKey, this.cm.getValue());
        this.saveHint = '已保存到本机';
        this.dirty = false;
      } catch {
        this.saveHint = '未能保存草稿';
      }
    },
    save() {
      this.dirty = true;
      this.saveHint = '';
      clearTimeout(this.saveTimer);
      this.saveTimer = setTimeout(() => this.persist(), 350);
    },
    changeLanguage(lang) {
      this.persist();
      this.language = lang;
      this.draftKey = [
        'cswork:sduoj',
        this.owner,
        this.key,
        this.codingMode,
        lang,
      ].join(':');
      const templates =
        this.codingMode === 'leetcode'
          ? this.detail?.leetcodeTemplates
          : this.detail?.starters;
      let draft;
      try {
        draft = localStorage.getItem(this.draftKey);
      } catch {}
      this.dirty = false;
      this.saveHint = draft != null ? '已恢复本机草稿' : '';
      this.cm.setOption('mode', syntax[lang] || 'text/plain');
      this.cm.setValue(draft ?? templates?.[lang] ?? starters[lang] ?? '');
      this.cm.clearHistory();
    },
    switchMode(mode) {
      this.codingMode = mode;
      this.changeLanguage(
        this.available.includes(this.language)
          ? this.language
          : this.available[0],
      );
    },
    async load() {
      this.controller?.abort();
      this.controller = new AbortController();
      const signal = this.controller.signal;
      Object.assign(this, {
        result: null,
        receipt: null,
        detail: null,
        expired: false,
        loading: !!this.user,
        busy: false,
        error: '',
        loadError: '',
      });
      this.retry = null;
      this.switchMode('acm');
      if (!this.user) {
        this.cm.setOption('readOnly', false);
        return;
      }
      this.cm.setOption('readOnly', true);
      try {
        const detail = await judgeRequest(
          'problems/' + encodeURIComponent(this.key),
          signal,
        );
        if (signal.aborted) return;
        this.detail = detail;
        if (
          this.guestDraft &&
          this.modes.includes('acm') &&
          this.available.includes(this.guestDraft.language)
        ) {
          this.changeLanguage(this.guestDraft.language);
          if (!this.saveHint) {
            this.cm.setValue(this.guestDraft.code);
            this.cm.clearHistory();
            this.save();
          } else this.$Message.info('已恢复账号草稿，访客草稿仍保存在本机。');
          this.guestDraft = null;
        } else
          this.switchMode(this.modes.includes('leetcode') ? 'leetcode' : 'acm');
      } catch (e) {
        if (!signal.aborted) {
          this.loadError = e.message;
          this.expired = e.status === 401;
        }
      } finally {
        if (!signal.aborted) {
          this.loading = false;
          this.cm.setOption('readOnly', false);
        }
      }
    },
    async submit(mode) {
      if (this.blocked || !this.detail) return;
      this.persist();
      const code = this.cm.getValue();
      if (!code.trim()) {
        this.error = '请先输入代码。';
        return;
      }
      const payload = {
        problemId: this.key,
        language: this.language,
        codingMode: this.codingMode,
        code,
        mode,
      };
      const fingerprint = JSON.stringify(payload);
      if (this.retry?.fingerprint !== fingerprint)
        this.retry = { fingerprint, key: crypto.randomUUID() };
      this.receipt = null;
      this.result = null;
      await this.resume({ ...payload, idempotencyKey: this.retry.key });
    },
    async resume(payload) {
      if (this.busy) return;
      this.busy = true;
      this.error = '';
      const signal = this.controller.signal;
      try {
        if (payload) {
          const job = await judgeRequest('submissions', signal, payload);
          if (signal.aborted) return;
          this.retry = null;
          this.receipt = job.id;
          this.result = { ...job, mode: payload.mode };
          if (Array.isArray(job.cases) && !pending.has(job.status)) {
            this.$emit('submitted', job);
            return;
          }
        }
        for (let attempt = 0; attempt < 80; attempt++) {
          const item = await judgeRequest(
            'submissions/' + encodeURIComponent(this.receipt),
            signal,
          );
          if (signal.aborted) return;
          this.result = item;
          if (!pending.has(item.status)) {
            this.$emit('submitted', item);
            return;
          }
          await new Promise((resolve) =>
            setTimeout(resolve, Math.min(3000, 800 + attempt * 150)),
          );
        }
        this.error = '仍在评测，可稍后查询结果。';
      } catch (e) {
        if (!signal.aborted) {
          this.error = e.message;
          this.expired = e.status === 401;
        }
      } finally {
        if (!signal.aborted) this.busy = false;
      }
    },
    async copy(value) {
      try {
        await navigator.clipboard.writeText(value);
        this.$Message.success('已复制');
      } catch {
        this.$Message.warning('请选中文本复制');
      }
    },
  },
};
</script>
<style scoped>
.problem-title,
.actions,
.editor-head {
  display: flex;
  align-items: center;
  gap: 10px;
  flex-wrap: wrap;
}
.problem-title {
  margin: 8px 0 18px;
  justify-content: center;
}
.related {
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
}
.problem-title h1 {
  font-size: 21px;
  line-height: 1.4;
  color: #17233d;
}
.detail-oj button.back,
.detail-oj button.copy {
  border: none;
  background: transparent;
  color: #2566bc;
  cursor: pointer;
}
.copy {
  float: right;
}
.box {
  margin-bottom: 16px;
  min-width: 0;
}
.editor-head strong,
.actions span {
  margin-right: auto;
}
.editor-head select {
  border: 1px solid #dcdee2;
  background: white;
  border-radius: 4px;
  padding: 6px 8px;
  font-size: 13px;
  color: #303b51;
}
.muted,
.limits,
.actions span {
  color: #657184;
  font-size: 13px;
}
.muted {
  margin: 12px 0;
}
.actions {
  padding: 12px;
  border-top: 1px solid #e8eaec;
}
.problem-markdown {
  font-size: 15px;
  line-height: 1.85;
  color: #303b51;
  overflow-wrap: anywhere;
}
.problem-markdown p {
  white-space: pre-wrap;
}
.problem-markdown h4,
.problem-example + .problem-example {
  margin-top: 14px;
}
.detail-oj pre {
  background: #f6f8fb;
  white-space: pre-wrap;
  overflow-wrap: anywhere;
  border-radius: 4px;
  padding: 10px;
  margin-top: 6px;
}
.pass {
  color: #098659;
}
.fail {
  color: #bb2626;
}
details {
  margin-top: 8px;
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
.detail-oj .code-body .CodeMirror {
  height: clamp(300px, 50vh, 620px);
  font:
    14px/1.65 Menlo,
    Consolas,
    monospace;
}
</style>
