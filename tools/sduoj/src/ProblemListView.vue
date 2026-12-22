<!-- Copyright 2020–2021 the original author or authors. GPL-3.0.
     SDUOJ ProblemListView, adapted for CSWork on 2026-12-21. -->
<template>
  <div>
    <TrackNav :active="group" :counts="counts" />
    <div class="grid" :class="{ chaptered: isList }">
      <Card class="problem-set" :padding="0" dis-hover>
        <div class="problem-set-header" slot="title">
          <h1>{{ groupNames[group] || '题库' }}</h1>
          <small>{{ filtered.length }} 题</small>
          <small v-if="externalCount"
            >站内 {{ filtered.length - externalCount }} · 站外
            {{ externalCount }}</small
          >
          <small v-if="group === 'oa'"
            >代码评测 {{ filtered.filter((p) => p.judgeAvailable).length }} ·
            单选自测 {{ filtered.filter((p) => isQuiz(p)).length }} · 仅阅读
            {{
              filtered.filter((p) => !p.judgeAvailable && !isQuiz(p)).length
            }}</small
          >
          <select
            v-if="isList"
            aria-label="章节目录"
            v-model="tag"
            class="chapter-select"
          >
            <option value="">全部 {{ topics.length }} 个章节</option>
            <option v-for="[label, n] in topics" :key="label" :value="label">
              {{ label }}（{{ n }}）
            </option>
          </select>
          <a
            class="advanced"
            :href="
              '/sduoj/work?view=problems' +
              (advanced ? '&library=' + advanced : '')
            "
            >专题训练</a
          >
          <button v-if="tag && !isList" class="clearTag" @click="tag = ''">
            {{ tag }} ×
          </button>
        </div>
        <div class="problem-set-content">
          <div v-if="isList" class="chapter-bar">
            <button :aria-pressed="!tag" @click="tag = ''">全部章节</button>
            <button
              v-for="item in topics"
              :key="item[0]"
              :aria-pressed="tag === item[0]"
              @click="filterTag(item[0])"
            >
              {{ item[0] }} <small>{{ item[1] }}</small>
            </button>
          </div>
          <Table
            :columns="columns"
            :data="problems"
            class="problem-set-content-table"
            no-data-text="没有符合条件的题目，请调整筛选条件"
          >
            <template slot="code" slot-scope="{ row }"
              ><span class="oj-num" :title="row.key">{{
                row.ref ||
                (compact ? mobileCode(row.key) : row.key.toUpperCase())
              }}</span></template
            >
            <template slot="title" slot-scope="{ row }">
              <a
                v-if="row.external"
                class="question"
                :href="row.external"
                target="_blank"
                rel="noopener noreferrer"
                >{{ row.title }} ↗</a
              >
              <a
                v-else
                class="question"
                :href="href(row)"
                @click="remember(row)"
                >{{ row.title }}</a
              ><small class="chapter-label" v-if="row.chapter"
                >{{ row.stage ? row.stage + ' · ' : ''
                }}{{ row.chapter }}</small
              >
            </template>
            <template slot="state" slot-scope="{ row }"
              ><span v-if="row.external" class="reading">站外</span
              ><span v-else-if="done.has(row.key)" class="Easy">已通过</span
              ><span v-else-if="isQuiz(row)" class="Easy">自测</span
              ><span v-else-if="row.judgeAvailable === false" class="reading"
                >仅阅读</span
              ><span v-else class="empty">—</span></template
            >
          </Table>
          <Page
            class="problem-set-content-page"
            size="small"
            :show-elevator="!compact"
            :show-sizer="!compact"
            :simple="compact"
            :total="filtered.length"
            :current="page"
            :page-size="size"
            :page-size-opts="[15, 30, 50]"
            @on-change="turn"
            @on-page-size-change="changeSize"
          />
        </div>
      </Card>
      <aside>
        <select class="bank-source" aria-label="题库分类" v-model="group">
          <option value="">全部题目（{{ bank.length }}）</option>
          <option v-for="(label, key) in groupNames" :key="key" :value="key">
            {{ label }}（{{ counts[key] || 0 }}）
          </option>
        </select>
        <Input
          v-model="query"
          clearable
          suffix="ios-search"
          placeholder="搜索题号、题名或标签"
        />
        <select
          v-if="group === 'oa'"
          class="bank-source"
          v-model="company"
          aria-label="选择公司"
        >
          <option value="">全部公司</option>
          <option v-for="c in companies" :key="c[0]" :value="c[0]">
            {{ c[0] }}（{{ c[1] }}）
          </option>
        </select>
        <Card v-if="!isList" dis-hover class="problem-tags" :padding="0">
          <h2 slot="title">标签</h2>
          <select class="mobileTopic" v-model="tag" aria-label="专题">
            <option value="">全部专题</option>
            <option v-for="t in topics" :key="t[0]" :value="t[0]">
              {{ t[0] }} ({{ t[1] }})
            </option>
          </select>
          <div class="taglist">
            <button
              v-for="t in topics"
              :key="t[0]"
              :class="{ chosen: tag === t[0] }"
              :title="t[0]"
              @click="filterTag(t[0])"
            >
              {{ short[t[0]] || t[0] }}
            </button>
          </div>
        </Card>
        <div class="filters">
          <select v-model="level" aria-label="难度">
            <option value="">全部难度</option>
            <option v-for="(label, k) in levels" :value="k" :key="k">
              {{ label }}
            </option>
          </select>
          <select v-model="status" aria-label="状态">
            <option value="">全部状态</option>
            <option value="solved">已通过</option>
            <option value="todo">未通过</option>
            <option value="ready">代码评测</option>
            <option v-if="!group || group === 'oa'" value="quiz">
              单选自测
            </option>
            <option v-if="isList && group !== 'line500'" value="external">
              站外练习
            </option>
            <option v-else-if="!isList" value="read">仅阅读</option>
          </select>
          <Button @click="reset">重置</Button
          ><Button icon="ios-shuffle" :disabled="!filtered.length" @click="pick"
            >随机一题</Button
          >
        </div>
      </aside>
    </div>
  </div>
</template>
<script>
import { oaQuiz } from '../../../lib/oa-quiz.ts';
import TrackNav from './TrackNav.vue';
import { trackRows, chapters, uniqueExercises } from './tracks.js';
import { groupNames } from './catalog.js';
import { questionLink } from './links.js';
import { rememberProblemSequence } from '../../../lib/problem-sequence.ts';
export default {
  components: { TrackNav },
  props: ['bank', 'solved', 'filters', 'sql'],
  data() {
    const params = new URLSearchParams(this.filters);
    const group = params.get('group');
    const size = Number(params.get('size'));
    return {
      groupNames,
      group: this.sql ? 'sql' : Object.hasOwn(groupNames, group) ? group : '',
      company: group === 'oa' ? params.get('company') || '' : '',
      query: params.get('q') || '',
      level: params.get('level') || '',
      tag: params.get('tag') || '',
      status: params.get('status') || '',
      page: Math.max(1, parseInt(params.get('p')) || 1),
      size: [15, 30, 50].includes(size) ? size : 15,
      compact: innerWidth < 820,
      levels: { Easy: '简单', Medium: '中等', Hard: '困难' },
    };
  },
  computed: {
    counts() {
      const result = {};
      for (const p of this.bank)
        for (const key of p.groups) result[key] = (result[key] || 0) + 1;
      for (const [key, entries] of chapters)
        if (key !== 'line500')
          result[key] = new Set(
            entries.map((item) => item.ref || item.number),
          ).size;
      return result;
    },
    advanced() {
      return ['', 'lc', 'line500', 'rest', 'bk'].includes(this.group)
        ? ''
        : this.group === 'pd'
          ? 'sql'
          : this.group;
    },
    companies() {
      const counts = new Map();
      for (const p of this.bank)
        if (p.companyName && p.groups.includes('oa'))
          counts.set(p.companyName, (counts.get(p.companyName) || 0) + 1);
      return [...counts].sort((a, b) => a[0].localeCompare(b[0]));
    },
    isList() {
      return chapters.has(this.group);
    },
    externalCount() {
      return this.filtered.filter((p) => p.external).length;
    },
    pool() {
      const rows = trackRows(this.bank, this.group);
      return this.company
        ? rows.filter((p) => p.companyName === this.company)
        : rows;
    },
    listHash() {
      const params = new URLSearchParams();
      for (const [k, v] of Object.entries({
        group: this.group,
        company: this.company,
        q: this.query,
        level: this.level,
        status: this.status,
        tag: this.tag,
        p: this.page > 1 ? this.page : '',
        size: this.size === 15 ? '' : this.size,
      }))
        if (v) params.set(k, v);
      return '#/problem' + (params.size ? '?' + params : '');
    },
    done() {
      return new Set(this.solved);
    },
    short() {
      return {
        哈希计数与关系建模: '哈希表',
        链表与指针: '链表',
        双指针与滑动窗口: '双指针',
        二分查找与答案二分: '二分查找',
        回文与区间状态: '回文',
        字符串解析与匹配: '字符串',
        实用位运算与数值边界: '位运算',
        回溯枚举与去重: '回溯',
        '栈、单调队列与堆': '单调栈',
        字符串拆分与构造: '字符串构造',
        数组原地操作与排序: '数组',
        约束搜索与剪枝: '剪枝',
        贪心与调度: '贪心',
        前缀和与区间: '前缀和',
        网格路径与二维状态: '网格路径',
        动态规划入门与状态设计: '动态规划',
        字符串匹配与编辑: '字符串匹配',
        二叉树遍历与结构: '二叉树',
        二叉搜索树: '搜索树',
        二叉树构造与变换: '树的构造',
        树上路径与递归汇总: '树上路径',
        股票交易状态机: '股票交易',
        最短路径与图状态: '最短路',
        网格遍历与多源搜索: '图遍历',
        '缓存、随机访问与流式索引': '缓存设计',
        状态机与连续序列: '状态机',
        容器与迭代接口设计: '迭代器',
        拓扑排序与依赖关系: '拓扑排序',
        图连通性与并查集: '并查集',
        背包与组合计数: '背包',
        '字典、文件系统与序列化': '字典树',
        子序列与偏序关系: '子序列',
        生成树与树形图: '生成树',
        '路径、树形与对抗状态': '博弈',
        分段与调度优化: '分段调度',
      };
    },
    topics() {
      const map = new Map();
      this.pool.forEach((p) =>
        (this.isList ? [p.chapter] : p.tags).forEach((t) =>
          map.set(t, (map.get(t) || 0) + 1),
        ),
      );
      return Array.from(map);
    },
    filtered() {
      const q = this.query
        .trim()
        .toLowerCase()
        .replace(/^lc[- ]?/, '');
      const exact = this.pool.find((p) => p.key.toLowerCase() === q);
      const rows = (exact ? [exact] : this.pool).filter(
        (p) =>
          (!q ||
            (/^\d+$/.test(q)
              ? p.id === Number(q)
              : [
                  p.ref,
                  p.stage,
                  p.title,
                  p.titleEn,
                  p.key,
                  p.companyName,
                  ...p.tags,
                  this.short[p.tags[0]],
                ]
                  .join(' ')
                  .toLowerCase()
                  .includes(q))) &&
          (!this.tag ||
            (this.isList
              ? p.chapter === this.tag
              : p.tags.includes(this.tag))) &&
          (!this.level || this.level === p.difficulty) &&
          (!this.status ||
            (this.status === 'external'
              ? !!p.external
              : this.status === 'quiz'
                ? this.isQuiz(p)
                : this.status === 'read'
                  ? !p.external && !this.isQuiz(p) && p.judgeAvailable === false
                  : this.status === 'ready'
                    ? p.judgeAvailable !== false
                    : this.status === 'solved'
                      ? this.done.has(p.key)
                      : p.judgeAvailable !== false && !this.done.has(p.key))),
      );
      return this.isList ? uniqueExercises(rows) : rows;
    },
    problems() {
      return this.filtered.slice(
        (this.page - 1) * this.size,
        this.page * this.size,
      );
    },
    columns() {
      return [
        { title: '#', slot: 'code', width: this.compact ? 80 : 190 },
        { title: '题目', slot: 'title' },
        {
          title: '状态',
          slot: 'state',
          width: this.compact ? 68 : 95,
          align: 'right',
        },
      ];
    },
  },
  watch: {
    company() {
      this.tag = '';
      this.page = 1;
    },
    group() {
      this.reset();
      this.$emit('category', this.group);
      this.tag = '';
      this.page = 1;
    },
    listHash(hash) {
      if (!this.$isDestroyed) history.replaceState(history.state, '', hash);
    },
    query() {
      this.page = 1;
    },
    tag() {
      this.page = 1;
    },
    status() {
      this.page = 1;
    },
    level() {
      this.page = 1;
    },
    filtered(rows) {
      if (this.page > Math.ceil(rows.length / this.size)) this.page = 1;
    },
  },
  mounted() {
    if (this.page > Math.ceil(this.filtered.length / this.size)) this.page = 1;
    window.addEventListener('resize', this.resize);
  },
  beforeDestroy() {
    window.removeEventListener('resize', this.resize);
  },
  methods: {
    isQuiz(p) {
      return p.judgeAvailable === false && !!oaQuiz(p.key);
    },
    mobileCode(key) {
      const oa = /^oa-(.+)-(\d+)$/.exec(key);
      return oa ? oa[1].toUpperCase() + ' · ' + oa[2] : key.toUpperCase();
    },
    href(row) {
      return questionLink(row, this.listHash);
    },
    remember(row) {
      if (row.judgeAvailable !== false)
        rememberProblemSequence(
          this.filtered
            .filter((p) => p.judgeAvailable !== false)
            .map((p) => p.key),
          this.advanced || undefined,
        );
    },
    resize() {
      this.compact = innerWidth < 820;
    },
    reset() {
      this.company = this.query = this.level = this.status = this.tag = '';
    },
    filterTag(t) {
      this.tag = this.tag === t ? '' : t;
      window.scrollTo(0, 0);
    },
    turn(n) {
      this.page = n;
      window.scrollTo(0, 0);
    },
    changeSize(n) {
      this.size = n;
      this.turn(1);
    },
    pick() {
      const p = this.filtered[Math.floor(Math.random() * this.filtered.length)];
      this.remember(p);
      if (p.external) window.open(p.external, '_blank', 'noopener,noreferrer');
      else location.assign(this.href(p));
    },
  },
};
</script>
