// 同源请求。仅服务端决定题面权限、样例和评测结果。
export const pending = new Set([
  'pending',
  'submitting',
  'queued',
  'compiling',
  'running',
  'judging',
  'processing',
]);
export const verdicts = {
  pending: '等待处理',
  submitting: '提交中',
  queued: '排队中',
  compiling: '编译中',
  running: '运行中',
  judging: '评测中',
  processing: '处理中',
  accepted: '通过',
  wrong_answer: '答案错误',
  compile_error: '编译错误',
  runtime_error: '运行错误',
  time_limit: '超出时间限制',
  memory_limit: '超出内存限制',
  output_limit: '输出过长',
  completed: '运行完成',
  finished: '运行完成',
  executed: '运行完成',
  system_error: '系统错误',
  internal_error: '系统错误',
  canceled: '已取消',
  cancelled: '已取消',
  skipped: '未运行',
};
export async function judgeRequest(path, signal, payload) {
  const ctl = new AbortController();
  const cancel = () => ctl.abort();
  signal.throwIfAborted();
  signal.addEventListener('abort', cancel, { once: true });
  const timer = setTimeout(cancel, 30000);
  try {
    const response = await fetch('/api/oj/' + path, {
      method: payload ? 'POST' : 'GET',
      headers: {
        'X-Language': 'zh',
        'X-Locale': 'zh',
        ...(payload ? { 'Content-Type': 'application/json' } : {}),
      },
      body: payload ? JSON.stringify(payload) : undefined,
      signal: ctl.signal,
    });
    const data = await response.json().catch(() => null);
    if (!response.ok || !data) {
      throw Object.assign(
        new Error(data?.error || '服务暂不可用，请稍后重试。'),
        { status: response.status },
      );
    }
    return data;
  } catch (e) {
    if (!e.status) throw new Error('请求未完成，请检查网络后重试。');
    throw e;
  } finally {
    clearTimeout(timer);
    signal.removeEventListener('abort', cancel);
  }
}
