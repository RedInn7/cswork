<!--
   Copyright 2020-2021 the original author or authors.

   Licensed under the General Public License, Version 3.0 (the "License");
   you may not use this file except in compliance with the License.
   You may obtain a copy of the License at

        https://www.gnu.org/licenses/gpl-3.0.en.html
 -->
<!-- Adapted from SDUOJ/sduoj-web SubmissionListView for CS Work, 2026. -->
<template>
  <div class="oj-records">
    <Card v-if="!user" dis-hover class="guest">
      <Icon type="ios-lock-outline" size="36" />
      <h2>登录后查看提交记录</h2>
      <p>请使用右上角的登录入口，查看你的评测结果。</p>
    </Card>
    <template v-else>
      <Card dis-hover>
        <h3 slot="title">我的提交</h3>
        <div slot="extra">
          <Button size="small" @click="reset">重置筛选</Button>
        </div>
        <Row :gutter="16">
          <Col :xs="24" :sm="12">
            <Input
              v-model.trim="query"
              search
              clearable
              placeholder="搜索题号或题目名称"
              @on-change="page = 1"
            />
          </Col>
          <Col :xs="12" :sm="6">
            <Select
              v-model="status"
              clearable
              placeholder="评测结果"
              @on-change="page = 1"
            >
              <Option v-for="s in statuses" :key="s" :value="s">{{
                verdict(s)
              }}</Option>
            </Select>
          </Col>
          <Col :xs="12" :sm="6">
            <Select
              v-model="language"
              clearable
              placeholder="编程语言"
              @on-change="page = 1"
            >
              <Option v-for="l in languages" :key="l" :value="l">{{
                pretty(l)
              }}</Option>
            </Select>
          </Col>
        </Row>
      </Card>
      <Card class="records-list" :padding="0" dis-hover>
        <p class="summary">
          最近 100 次正式提交中，匹配 {{ filtered.length }} 条
        </p>
        <div class="records-scroll">
          <table>
            <thead>
              <tr>
                <th>题目</th>
                <th>评测结果</th>
                <th>通过用例</th>
                <th>语言</th>
                <th>耗时</th>
                <th>内存</th>
                <th>提交时间</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="r in visible" :key="r.id">
                <td>
                  <button
                    v-if="titles[r.problem_id]"
                    type="button"
                    @click="$emit('open', r.problem_id)"
                  >
                    {{ titles[r.problem_id] }}
                  </button>
                  <span v-else>{{ r.problem_id }}</span>
                </td>
                <td>
                  <span :class="color(r.status)">{{ verdict(r.status) }}</span>
                </td>
                <td>{{ r.total ? r.passed + ' / ' + r.total : '—' }}</td>
                <td>{{ pretty(r.language) }}</td>
                <td>{{ r.runtime == null ? '—' : r.runtime + ' ms' }}</td>
                <td>
                  {{
                    r.memory == null
                      ? '—'
                      : (r.memory / 1024).toFixed(1) + ' MB'
                  }}
                </td>
                <td>
                  {{
                    new Date(r.created_at).toLocaleString('zh-CN', {
                      hour12: false,
                    })
                  }}
                </td>
              </tr>
            </tbody>
          </table>
        </div>
        <p v-if="!visible.length" class="empty">
          {{ records.length ? '没有符合筛选条件的提交' : '暂无提交记录' }}
        </p>
        <Page
          v-if="filtered.length > size"
          size="small"
          :total="filtered.length"
          :current.sync="page"
          :page-size="size"
        />
      </Card>
    </template>
  </div>
</template>

<script>
import { verdicts as labels } from './judge.js';
export default {
  props: { user: Object, records: Array, bank: Array },
  data: () => ({ query: '', language: '', status: '', page: 1, size: 15 }),
  computed: {
    titles() {
      return Object.fromEntries(
        this.bank.map((p) => [
          p.key || 'lc-' + p.id,
          (p.key?.toUpperCase() || p.id) + '. ' + p.title,
        ]),
      );
    },
    statuses() {
      return [...new Set(this.records.map((r) => r.status))];
    },
    languages() {
      return [...new Set(this.records.map((r) => r.language))];
    },
    filtered() {
      const q = this.query.toLowerCase();
      return this.records.filter(
        (r) =>
          (!this.status || r.status === this.status) &&
          (!this.language || r.language === this.language) &&
          (r.problem_id + ' ' + (this.titles[r.problem_id] || ''))
            .toLowerCase()
            .includes(q),
      );
    },
    visible() {
      return this.filtered.slice(
        (this.page - 1) * this.size,
        this.page * this.size,
      );
    },
  },
  watch: {
    user() {
      this.reset();
    },
    filtered(rows) {
      if ((this.page - 1) * this.size >= rows.length) this.page = 1;
    },
  },
  methods: {
    reset() {
      this.query = this.status = this.language = '';
      this.page = 1;
    },
    verdict(s) {
      return labels[s] || s;
    },
    color(s) {
      return s === 'accepted'
        ? 'ac'
        : /error|limit|wrong/.test(s)
          ? 'wa'
          : 'waiting';
    },
    pretty(s) {
      return (
        {
          cpp: 'C++',
          python: 'Python',
          python3: 'Python 3',
          java: 'Java',
          javascript: 'JavaScript',
          go: 'Go',
          rust: 'Rust',
          c: 'C',
        }[s] || s
      );
    },
  },
};
</script>

<style scoped>
.guest,
.empty {
  text-align: center;
  padding: 60px 0;
}
.guest h2 {
  margin: 12px 0 20px;
  font-size: 18px;
}
.records-list {
  margin-top: 18px;
}
.summary {
  padding: 13px 18px;
  color: #646e7f;
}
.records-scroll {
  overflow-x: auto;
}
table {
  width: 100%;
  border-collapse: collapse;
  font-size: 14px;
  font-variant-numeric: tabular-nums;
}
th,
td {
  padding: 13px 16px;
  text-align: left;
  white-space: nowrap;
  border-bottom: 1px solid #e8eaec;
}
th {
  background: #f8f8f9;
}
td:first-child {
  min-width: 140px;
  max-width: 330px;
  white-space: normal;
  overflow-wrap: anywhere;
}
button[type='button'] {
  cursor: pointer;
}
td button {
  background: none;
  border: 0;
  text-align: left;
  font: inherit;
  color: #206cc6;
}
td button:hover {
  text-decoration: underline;
}
tbody tr:hover {
  background: #f1f7ff;
}
.ac {
  color: #138248;
}
.wa {
  color: #bf3542;
}
.waiting {
  color: #95600c;
}
.ivu-page {
  text-align: right;
  margin: 18px 14px;
}
@media (max-width: 767px) {
  .ivu-col:first-child {
    margin-bottom: 12px;
  }
  th,
  td {
    padding: 12px 10px;
  }
}
</style>
