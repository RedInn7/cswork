<!-- Copyright 2020–2021 the original author or authors. GPL-3.0.
     SDUOJ ProblemListView, adapted for CSWork SQL on 2026-12-21. -->
<template>
  <div class="grid sql-track">
    <Card class="problem-set" :padding="0" dis-hover>
      <div slot="title" class="problem-set-header">
        <h1>SQL 专项</h1>
        <button v-if="tag" class="clearTag" @click="tag = ''">
          {{ tag }} ×
        </button>
        <small>{{ filtered.length }} 题</small>
      </div>
      <div class="sql-info" v-if="!user">
        登录后可查看完整题面、运行 SQL 并提交评测。
      </div>
      <table>
        <thead>
          <tr>
            <th>题号</th>
            <th>题目</th>
            <th class="topic-col">专题</th>
            <th>难度</th>
            <th v-if="user" class="status-col">近半年通过</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="row in visible" :key="row.key">
            <td>{{ row.key.toUpperCase() }}</td>
            <td>
              <a :href="'#/sql/' + row.key" class="question">{{ row.title }}</a>
            </td>
            <td class="topic-col">{{ row.tags.join('、') }}</td>
            <td :class="row.difficulty">{{ levels[row.difficulty] }}</td>
            <td v-if="user" class="status-col">
              <span v-if="row.solved" class="Easy">已通过</span
              ><span v-else>—</span>
            </td>
          </tr>
        </tbody>
      </table>
      <p v-if="!filtered.length" class="sql-info">
        {{
          problems.length
            ? '没有符合条件的题目，请调整筛选条件。'
            : '当前没有可查看的 SQL 题目。'
        }}
      </p>
      <Page
        v-if="filtered.length > size"
        size="small"
        class="problem-set-content-page"
        :total="filtered.length"
        :current="page"
        :page-size="size"
        @on-change="turn"
      />
    </Card>
    <aside>
      <Input
        v-model="query"
        clearable
        suffix="ios-search"
        placeholder="搜索题号、题名或专题"
      />
      <Card dis-hover class="problem-tags" :padding="0">
        <h2 slot="title">专题</h2>
        <select class="mobileTopic" v-model="tag" aria-label="选择专题">
          <option value="">全部专题</option>
          <option v-for="t in topics" :key="t" :value="t">{{ t }}</option>
        </select>
        <div class="taglist">
          <button
            v-for="t in topics"
            :key="t"
            :class="{ chosen: tag === t }"
            @click="tag = tag === t ? '' : t"
          >
            {{ t }}
          </button>
        </div>
      </Card>
      <div class="filters">
        <select v-model="level" aria-label="选择难度">
          <option value="">全部难度</option>
          <option v-for="(name, k) in levels" :key="k" :value="k">
            {{ name }}
          </option>
        </select>
        <Button @click="reset">重置筛选</Button>
      </div>
    </aside>
  </div>
</template>
<script>
export default {
  props: { problems: { type: Array, required: true }, user: Object },
  data: () => ({
    page: 1,
    size: 15,
    query: '',
    tag: '',
    level: '',
    levels: { Easy: '简单', Medium: '中等', Hard: '困难' },
  }),
  computed: {
    topics() {
      return [...new Set(this.problems.flatMap((row) => row.tags))];
    },
    filtered() {
      const q = this.query.trim().toLowerCase();
      return this.problems.filter(
        (row) =>
          (!this.level || this.level === row.difficulty) &&
          (!this.tag || row.tags.includes(this.tag)) &&
          [row.key, row.title, ...row.tags].some((v) =>
            v.toLowerCase().includes(q),
          ),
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
    query() {
      this.page = 1;
    },
    tag() {
      this.page = 1;
    },
    level() {
      this.page = 1;
    },
    problems() {
      if ((this.page - 1) * this.size >= this.filtered.length) this.page = 1;
    },
  },
  methods: {
    turn(n) {
      this.page = n;
      window.scrollTo(0, 0);
    },
    reset() {
      this.query = this.tag = this.level = '';
      this.page = 1;
    },
  },
};
</script>
<style scoped>
.sql-info {
  padding: 14px 18px;
  color: #626d7b;
}
small {
  margin-left: auto;
  color: #667180;
}
table {
  width: 100%;
  border-collapse: collapse;
  font-size: 14px;
}
th,
td {
  height: 48px;
  padding: 8px 14px;
  border-bottom: 1px solid #e8eaec;
  text-align: left;
}
th {
  height: 43px;
  background: #f8f8f9;
  color: #515a6e;
}
td:first-child,
td:nth-child(4) {
  white-space: nowrap;
}
tbody tr:hover {
  background: #fafafa;
}
.Medium {
  color: #996000;
}
.Hard {
  color: #b41c24;
}
.taglist {
  grid-template-columns: 1fr;
}
@media (max-width: 700px) {
  .topic-col,
  .status-col {
    display: none;
  }
  th,
  td {
    padding: 8px;
    font-size: 13px;
  }
  .filters {
    grid-template-columns: 1fr 1fr;
  }
}
</style>
