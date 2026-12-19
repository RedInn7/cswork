'use client';

import track from '@/lib/content/baoyan.json';
import { ProblemTrack } from './sql-track';
import type { Navigate } from './learning';

/**
 * 保研机试 (?view=problems&library=by): coding tests from Chinese universities' graduate
 * recommendation exams (summer camps, pre-admission, September admission), grouped by school;
 * each row names its year, college and stage. Built with its packages by scripts/baoyan/build.ts.
 */
export function Baoyan(props: {
  navigate: Navigate;
  availableProblemIds: string[];
  activity: { problem_id: string }[];
  signedIn: boolean;
}) {
  return (
    <ProblemTrack
      {...props}
      library="by"
      track={track}
      copy={{
        kicker: ['保研机试 · 四种语言', 'Grad Exam (CN) · four languages'],
        title: ['高校计算机保研机试真题', 'Chinese Grad School Recommendation Coding Tests'],
        lead: [
          '国内高校计算机相关学院夏令营、预推免和九月推免上机考试的题目，按学校分组，每题标注年份、学院和阶段。题面和测试数据由 CSWork 依据公开的原题或考生回忆重新编写，题目下方注明出处。标准输入输出，Python、C++、Java、Go 都能提交，在线判题。',
          'Problems from the coding tests of Chinese universities\' computer science summer camps, pre-admission and September recommendation rounds, grouped by school and labelled with year, college and stage. CSWork rewrote each statement and its tests from the published original or from candidates\' recollections, and names the source under the statement. Standard input and output; submit in Python, C++, Java or Go, judged online.',
        ],
        progress: ['保研机试进度', 'Grad exam progress'],
        empty: ['保研机试正在上线，稍后再来。', 'The grad exam track is being published. Check back soon.'],
      }}
    />
  );
}
