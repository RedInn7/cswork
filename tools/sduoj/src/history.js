async function read(path) {
  const response = await fetch('/api/' + path, {
    credentials: 'same-origin',
    cache: 'no-store',
    headers: { 'X-Locale': 'zh', 'X-Language': 'zh' },
  });
  if (!response.ok) throw new Error('无法加载提交记录，请稍后重试');
  return response.json();
}

// The authenticated history groups every formal attempt by problem, even if
// the first AC predates the activity calendar or a later attempt failed.
export async function loadHistory() {
  const [boot, catalog] = await Promise.all([
    read('bootstrap'),
    read('oj/oa-library?catalog=1'),
  ]);
  const { person: user, submissions: records, daily } = boot;
  const byId = new Map(boot.problems.map((problem) => [problem.id, problem]));
  for (const item of catalog.items) {
    const original = byId.get(item.id);
    // Only the bootstrap grants access to judgeable problems. The OA
    // catalogue additionally exposes public read-only statements.
    if (!original && item.judgeStatus !== 'reading_only') continue;
    byId.set(item.id, {
      ...item,
      ...original,
      difficulty: item.difficulty ?? original?.difficulty,
      judgeAvailable: !!original && item.judgeStatus === 'ready',
    });
  }
  const history = user ? await read('oj/history') : { items: [] };
  const solved = history.items
    .filter((row) => row.firstAcAt != null)
    .map((row) => row.problemId);
  return {
    showCourses: !!boot.courses?.length,
    user,
    records,
    solved,
    problems: [...byId.values()],
    daily: daily?.id ?? null,
  };
}
