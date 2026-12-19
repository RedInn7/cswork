import { languagePath, localeOf, type Language } from './language';
import { oaCompanyPath } from './oa-company-brands';
import { hasEveryPage } from './seo';

/** Pass only visible companies to the browser. Hidden slugs stay on the server. */
export function featuredOaCompanies(hidden: ReadonlySet<string>) {
  return ['Amazon', 'Meta', 'Salesforce']
    .filter((name) => !hidden.has(name.toLowerCase()))
    .slice(0, 2);
}

/** The public directory and the homepage's structured data use the same destinations. */
export function homeResources(language: Language, companies: readonly string[]) {
  const zh = localeOf(language) === 'zh';
  const common = hasEveryPage(language) ? language : 'en';
  const link = (path: string, cn: string, en: string) => ({
    href: languagePath(path === '/oa' ? language : common, path),
    label: zh ? cn : en,
  });
  return [
    {
      title: zh ? '经典题单' : 'Interview lists',
      links: [
        link('/lists/leetcode-hot-100', 'LeetCode 热题 100', 'LeetCode Hot 100'),
        link('/lists/top-interview-150', '面试经典 150 题', 'Top Interview 150'),
        link('/lists/blind-75', 'Blind 75', 'Blind 75'),
        link('/lists', '全部题单', 'All problem lists'),
      ],
    },
    {
      title: zh ? '算法专题' : 'Algorithm topics',
      links: [
        link('/topics/two-pointers-windows', '双指针与滑动窗口', 'Two pointers and sliding windows'),
        link('/topics/binary-search', '二分查找', 'Binary search'),
        link('/topics/dp-foundations', '动态规划基础', 'Dynamic programming basics'),
        link('/topics', '全部算法专题', 'All algorithm topics'),
      ],
    },
    {
      title: zh ? '公司笔试' : 'Online assessments',
      links: [
        ...companies.map((name) =>
          link(oaCompanyPath(name.toLowerCase()), name + ' OA 真题', name + ' OA questions'),
        ),
        link('/oa', '按公司找 OA 真题', 'Browse OA questions by company'),
        link('/company/top', '公司面试高频 100 题', 'Top 100 company interview problems'),
      ],
    },
    {
      title: zh ? '面试准备' : 'Interview preparation',
      links: [
        link('/roadmap', '算法学习路线', 'Algorithm roadmap'),
        link('/library?type=coding_question', '编程面试题', 'Coding interview questions'),
        link('/library?type=experience', '面试经历', 'Interview experiences'),
        link('/library', '面试题与面经', 'Interview questions and experiences'),
      ],
    },
  ];
}
