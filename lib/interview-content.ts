import { splitLanguagePath } from './language';

/** Public interview library content and the former study-resources section. */
export const INTERVIEW_CONTENT_TYPES = ['coding_question', 'interview_question', 'experience'] as const;
export const RETIRED_CONTENT_TYPES = ['algorithm', 'guide', 'concept', 'article', 'cheatsheet'] as const;
export function isRetiredContentType(type: unknown): boolean {
  return RETIRED_CONTENT_TYPES.some((retired) => retired === type);
}

/** Older imported Markdown can point to a public article or its workspace view. */
export function isRetiredContentUrl(href: string): boolean {
  try {
    const url = new URL(href, 'https://cswork.org/');
    if (url.hostname !== 'cswork.org' && url.hostname !== 'www.cswork.org') return false;
    const { path } = splitLanguagePath(url.pathname);
    const type = url.searchParams.get('type');
    if (path === '/library' || path === '/library/') return isRetiredContentType(type);
    if (path.startsWith('/library/')) return isRetiredContentType(decodeURIComponent(path.split('/')[2]));
    if (path !== '/') return false;
    const view = url.searchParams.get('view');
    return view === 'resources' || (view === 'content' && isRetiredContentType(type));
  } catch {
    return false;
  }
}
