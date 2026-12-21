import track from '../../../lib/content/sql-track.json';

// 与主站 SQL 专项共用题号、分组和可见性规则，只展示服务端当前允许访问的题。
export async function loadSql() {
  const response = await fetch('/api/bootstrap', {
    credentials: 'same-origin',
    cache: 'no-store',
    headers: { 'X-Language': 'zh', 'X-Locale': 'zh' },
  });
  if (!response.ok) throw new Error('暂时无法加载 SQL 题库');
  const { problems, activity } = await response.json();
  const published = new Set(problems.map((item) => item.id));
  const accepted = new Set((activity || []).map((item) => item.problem_id));
  const levels = { 简单: 'Easy', 中等: 'Medium', 困难: 'Hard' };
  return track.problems
    .filter((item) => published.has(item.id))
    .map((item) => ({
      key: item.id,
      id: Number(item.id.slice(4)),
      title: item.titleZh,
      tags: track.groups
        .filter((group) => group.ids.includes(item.id))
        .map((group) => group.zh),
      difficulty: levels[item.difficulty],
      reason: '',
      samples: [],
      solved: accepted.has(item.id),
    }));
}
