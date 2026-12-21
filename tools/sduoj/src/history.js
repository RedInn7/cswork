async function read(path) {
  const response = await fetch('/api/' + path, {
    credentials: 'same-origin',
    cache: 'no-store',
    headers: { 'X-Locale': 'zh', 'X-Language': 'zh' },
  });
  if (!response.ok) throw new Error('无法加载提交记录，请稍后重试');
  return response.json();
}

// The bootstrap contains the last 100 formal submissions; completion status
// must come from the full curated sequence, independently of the history cap.
export async function loadHistory() {
  const { person, submissions } = await read('bootstrap?lite=1');
  if (!person) return { user: null, records: [], solved: [] };
  const { sequence, planTodo } = await read('oj/library');
  const pending = new Set(planTodo.map(([id]) => id));
  const solved = sequence
    .filter((id) => /^lc-\d+$/.test(id) && !pending.has(id))
    .map((id) => Number(id.slice(3)));
  return { user: person, records: submissions, solved };
}
