import classic from '../../../lib/content/classic-lists.json' with { type: 'json' };
import ling from '../../../lib/content/ling-curated-500.json' with { type: 'json' };

export const shelves = [
  [
    '题库',
    [
      ['', '全部题目'],
      ['line500', '灵神题单'],
      ['oa', 'OA 题目'],
      ['mock', '模拟 OA'],
      ['lc', '全部算法题'],
    ],
  ],
  [
    '经典题单',
    classic.map((list) => [
      list.slug,
      {
        'leetcode-hot-100': '热题 100',
        'top-interview-150': '面试经典 150',
        'cracking-the-coding-interview': '面试金典',
        'sword-offer': '剑指 Offer',
      }[list.slug] || list.nameZh,
    ]),
  ],
  [
    '专项',
    [
      ['sql', 'SQL 专项'],
      ['pd', 'Pandas'],
      ['core', 'Core Skills'],
      ['ml', 'ML Coding'],
      ['by', '保研机试'],
      ['bk', '书籍专项'],
      ['rest', 'REST API'],
    ],
  ],
];
export function trackHref(key) {
  return key === 'mock'
    ? '/sduoj/work?view=mock'
    : '#/problem' + (key ? '?group=' + key : '');
}
export const chapters = new Map([
  [
    'line500',
    ling.map((item) => ({
      number: item.number,
      chapter: item.sectionTitle,
      stage: item.stage,
    })),
  ],
]);
for (const list of classic) {
  chapters.set(
    list.slug,
    list.groups.flatMap((group) =>
      (group.refs || group.numbers.map((lc) => ({ lc }))).map((item) => ({
        number: item.lc,
        judge: item.judge,
        ref: item.ref,
        slug: item.slug,
        chapter: group.nameZh,
      })),
    ),
  );
}
// 题单按原章节、书号展示。仅在专题内加入站外练习，不计入站内题库和做题进度。
export function trackRows(bank, group) {
  const entries = chapters.get(group);
  if (!entries)
    return group ? bank.filter((p) => p.groups.includes(group)) : bank;
  const byId = new Map(bank.map((p) => [p.key, p]));
  return entries.flatMap(({ number, judge, chapter, ref, slug, stage }) => {
    const key = judge || 'lc-' + number;
    const problem = byId.get(key);
    if (group === 'line500' && !problem) return [];
    // 剑指 14-II 要求大数取模，不能用整数拆分 343 的通过记录代替。
    const modulo = group === 'sword-offer' && ref === '14-II';
    const source = slug
      ? 'https://leetcode.cn/problems/' + slug + '/'
      : 'https://leetcode.cn/problemset/?search=' + number;
    const row =
      problem && !modulo
        ? problem
        : {
            key: modulo ? 'offer-14-ii' : key,
            id: modulo ? ref : number,
            title: modulo
              ? '剪绳子 II（大数取模）'
              : ref
                ? '书籍原题 ' + ref
                : 'LeetCode ' + number,
            external: source,
            judgeAvailable: false,
            tags: [],
          };
    return [
      {
        ...row,
        chapter,
        stage,
        ref,
        tags: [...new Set([chapter, ...row.tags])],
      },
    ];
  });
}

// 同一题可以属于不同章节。全表只计一次，筛选章节时保留该章的顺序。
export function uniqueExercises(rows) {
  const seen = new Set();
  return rows.filter((row) => {
    const id = row.ref || row.key;
    if (seen.has(id)) return false;
    seen.add(id);
    return true;
  });
}
