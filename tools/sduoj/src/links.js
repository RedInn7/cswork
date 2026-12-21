export function questionLink(problem, from = '#/problem') {
  if (problem.judgeAvailable === false)
    return (
      '#/problem/' +
      encodeURIComponent(problem.key) +
      (from.includes('?') ? '?' + from.split('?')[1] : '')
    );
  return (
    '/sduoj/work?' +
    new URLSearchParams({ view: 'problem', problem: problem.key, from })
  );
}
