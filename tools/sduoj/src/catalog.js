import bank from './bank.json' with { type: 'json' };
import classic from '../../../lib/content/classic-lists.json' with { type: 'json' };

export const groupNames = {
  line500: '灵神题单',
  lc: '全部算法题',
  oa: 'OA 题目',
  by: '保研机试',
  core: 'Core Skills',
  ml: 'ML Coding',
  pd: 'Pandas',
  sql: 'SQL',
  bk: '书籍专项',
  rest: 'REST API',
  ...Object.fromEntries(classic.map((list) => [list.slug, list.nameZh])),
};

const levels = { 简单: 'Easy', 中等: 'Medium', 困难: 'Hard' };
const extras = new Map(bank.map((item) => ['lc-' + item.id, item]));
const memberships = new Map();
for (const list of classic) {
  for (const section of list.groups) {
    // 书籍题目优先使用对应算法题，没有对应题时使用书籍专项题号。
    const keys = section.refs
      ? section.refs.map((ref) => (ref.lc == null ? ref.judge : 'lc-' + ref.lc))
      : section.numbers.map((n) => 'lc-' + n);
    for (const key of keys) {
      if (!key) continue;
      if (!memberships.has(key)) memberships.set(key, new Set());
      memberships.get(key).add(list.slug);
    }
  }
}

// 仅补充接口中已可见的题目。题单快照不能单独决定题目是否公开。
export function buildCatalog(problems) {
  return problems.map((problem) => {
    const key = problem.id;
    const type = key.split('-')[0];
    const extra = extras.get(key);
    const difficulty = problem.difficulty || extra?.difficulty;
    const tags = new Set([
      ...(extra?.tags || []),
      ...(problem.companyName ? [problem.companyName] : []),
      ...(problem.tags || []),
    ]);
    return {
      ...problem,
      key,
      id: /^lc-\d+$/.test(key) ? Number(key.slice(3)) : key,
      title: problem.title || extra?.title || problem.titleEn || key,
      tags: [...tags],
      difficulty: levels[difficulty] || difficulty || '其他',
      reason: problem.reason || extra?.reason || '',
      samples: problem.samples?.length ? problem.samples : extra?.samples || [],
      groups: [
        type,
        ...(extra ? ['line500'] : []),
        ...(memberships.get(key) || []),
      ],
    };
  });
}
