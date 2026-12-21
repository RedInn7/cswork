<!-- Copyright 2020–2021 the original author or authors. GPL-3.0.
     SDUOJ ProblemListView, adapted for CSWork on 2026-12-21. -->
<template>
  <div class="grid">
    <Card class="problem-set" :padding="0" dis-hover>
      <div class="problem-set-header" slot="title">
        <h1>题库</h1>
        <button v-if="tag" class="clearTag" @click="tag = ''">
          {{ tag }} ×
        </button>
      </div>
      <div class="problem-set-content">
        <Table
          :columns="columns"
          :data="problems"
          class="problem-set-content-table"
          no-data-text="没有符合条件的题目，请调整筛选条件"
        >
          <template slot="code" slot-scope="{ row }"
            ><ProblemCode :problemCode="'LC-' + row.id"
          /></template>
          <template slot="title" slot-scope="{ row }">
            <a class="question" :href="'#/problem/' + row.id">{{
              row.title
            }}</a>
          </template>
          <template slot="state" slot-scope="{ row }"
            ><span v-if="done.has(row.id)" class="Easy">已通过</span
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
      <Input
        v-model="query"
        clearable
        suffix="ios-search"
        placeholder="搜索题号、题名或标签"
      />
      <Card dis-hover class="problem-tags" :padding="0">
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
        </select>
        <Button @click="reset">重置</Button
        ><Button icon="ios-shuffle" :disabled="!filtered.length" @click="pick"
          >随机一题</Button
        >
      </div>
    </aside>
  </div>
</template>
<script>
import ProblemCode from './ProblemCode.vue';
export default {
  components: { ProblemCode },
  props: ['bank', 'solved'],
  data: () => ({
    query: '',
    level: '',
    tag: '',
    status: '',
    page: 1,
    size: 15,
    compact: innerWidth < 820,
    levels: { Easy: '简单', Medium: '中等', Hard: '困难' },
  }),
  computed: {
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
      this.bank.forEach((p) =>
        p.tags.forEach((t) => map.set(t, (map.get(t) || 0) + 1)),
      );
      return Array.from(map);
    },
    filtered() {
      const q = this.query
        .trim()
        .toLowerCase()
        .replace(/^lc[- ]?/, '');
      return this.bank.filter(
        (p) =>
          (!q ||
            (/^\d+$/.test(q)
              ? p.id === Number(q)
              : (p.title + ' ' + p.tags.join(' ') + ' ' + this.short[p.tags[0]])
                  .toLowerCase()
                  .includes(q))) &&
          (!this.tag || p.tags.includes(this.tag)) &&
          (!this.level || this.level === p.difficulty) &&
          (!this.status || this.done.has(p.id) === (this.status === 'solved')),
      );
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
          title: '通过',
          slot: 'state',
          width: this.compact ? 68 : 95,
          align: 'right',
        },
      ];
    },
  },
  watch: {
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
    window.addEventListener('resize', this.resize);
  },
  beforeDestroy() {
    window.removeEventListener('resize', this.resize);
  },
  methods: {
    resize() {
      this.compact = innerWidth < 820;
    },
    reset() {
      this.query = this.level = this.status = this.tag = '';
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
      this.$emit(
        'open',
        this.filtered[Math.floor(Math.random() * this.filtered.length)].id,
      );
    },
  },
};
</script>
