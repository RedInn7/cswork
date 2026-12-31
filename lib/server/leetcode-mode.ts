import { createHash } from 'node:crypto';
import contracts from '@/lib/content/leetcode-contracts.json';
import constraints from '@/lib/content/leetcode-constraints.json';
import { oaFunction } from '@/lib/oa-function';
import type { Constraint } from '@/lib/testcase-fields';
import type { CodeLanguage, Language } from '@/lib/problems';
import { buildLeetCodeCpp, getLeetCodeCppTemplate } from './leetcode-cpp';
import { buildLeetCodeJava, getLeetCodeJavaTemplate } from './leetcode-java';
import { buildLeetCodeGo, getLeetCodeGoTemplate } from './leetcode-go';
import { buildOaContract } from './oa-function-mode';

type Contract = {
  number: number;
  templates: Record<CodeLanguage, string>;
  pythonWrapper: string;
  pythonTemplate: string;
  customInputHelp?: { zh: string; en: string } | null;
  nativeBridge: string;
  /** A design problem has classname and methods instead of params. */
  signature: {
    params?: { name: string; type: string }[];
    classname?: string;
    return?: { type: string };
    /** A void in-place problem prints this parameter. */
    output?: { paramindex: number };
  };
  /** The judge's own codec choices: identity-bearing nodes (specialId) print their own protocol. */
  spec: {
    number: number;
    method: string;
    parse: string;
    resultKind: string;
    specialId?: number;
  };
};
const problems = contracts.problems as Record<string, Contract>;
/** Prefix of every LeetCode-mode Python program and native bridge. */
export const LEETCODE_SUPPORT: string = contracts.support;
// A submission binds to the reviewed adapter snapshot; never reinterpret a
// queued submission against a different contract after deployment.
export const LEETCODE_HARNESS_VERSION = createHash('sha256')
  .update(JSON.stringify(contracts))
  .digest('hex');

// export.py emits the same Python imports before install() in every wrapper.
// Keep this prefix separate from the problem-specific invocation below it.
const pythonPrefix = problems['lc-1'].pythonWrapper.match(
  /^[\s\S]*?(?=^_cswork_runtime\.install\()/m,
)?.[0];
const oaRuntimeVersion = createHash('sha256')
  .update(JSON.stringify([contracts.version, contracts.nativeSourcesHash]))
  .update(LEETCODE_SUPPORT)
  .digest('hex');

/** An OA layout change only invalidates submissions for that adapter.
 * Existing LeetCode submissions keep the exact original asset fingerprint. */
export function leetcodeHarnessVersion(id: string) {
  if (!id.startsWith('oa-')) return LEETCODE_HARNESS_VERSION;
  const contract = leetcodeContract(id);
  if (!contract) return LEETCODE_HARNESS_VERSION;
  return createHash('sha256')
    .update(oaRuntimeVersion)
    .update(JSON.stringify(contract))
    .digest('hex');
}

/**
 * Startup only, never what a program computes or prints: no hsperfdata file in
 * /tmp. (The JDK classes typical programs load come from the image's default
 * CDS archive, which deploy/oj/build-java-cds.sh replaces; no flag needed.)
 */
export const JAVA_STARTUP_FLAGS = ['-XX:-UsePerfData'];

/**
 * The learner's JVM, for ACM runs and LeetCode bridges alike. -Xss64m (as on
 * Codeforces) lets recursive DFS go 10^5+ deep where 256k overflowed near 2000.
 * go-judge enforces memoryLimit through cgroup memory.max (no RLIMIT_AS or
 * RLIMIT_DATA under the cgroup pool), and thread stacks are reserved, not
 * committed: only the pages a run touches count against its limit.
 */
export function javaCommand(memoryKiB: number) {
  const heap = Math.max(8, Math.floor((memoryKiB / 1024) * 0.6));
  return [
    '/usr/bin/java',
    ...JAVA_STARTUP_FLAGS,
    `-Xmx${heap}m`,
    '-Xss64m',
    '-XX:ReservedCodeCacheSize=32m',
    '-XX:MaxMetaspaceSize=64m',
    '-XX:ActiveProcessorCount=1',
    '-cp',
    'main.jar',
    'Main',
  ];
}

export function leetcodeContract(id: string): Contract | null {
  if (!id.startsWith('oa-')) return problems[id] || null;
  const fn = oaFunction(id);
  if (!fn) return null;
  if (!pythonPrefix) throw new Error('缺少 Python 函数模式的公共导入');
  return buildOaContract(fn, pythonPrefix);
}

/**
 * The function's parameters, for one labelled custom-case field each. null keeps the raw
 * text: design problems, Codec round trips and problems with their own input help.
 */
export function leetcodeParams(id: string) {
  const c = leetcodeContract(id);
  if (
    !c?.signature.params ||
    c.signature.classname ||
    c.customInputHelp ||
    ['lc-297', 'lc-449'].includes(id)
  )
    return null;
  return c.signature.params.map(({ name, type }) => ({ name, type }));
}

/** Lengths and value ranges from the statement, checked against every judge case. */
export function leetcodeConstraints(id: string) {
  return (
    (constraints as Record<string, Record<string, Constraint>>)[id] ?? null
  );
}

/**
 * The type of what a run prints, so trees and lists can be drawn: a void in-place problem prints
 * its parameter. null for special node protocols, whose output is node ids, not a structure.
 */
export function leetcodeReturnType(id: string) {
  const c = leetcodeContract(id);
  if (!c || c.spec.specialId) return null;
  const { return: result, output, params } = c.signature;
  return (
    (result?.type === 'void'
      ? params?.[output?.paramindex ?? 0]?.type
      : result?.type) ?? null
  );
}

export function leetcodeTemplates(id: string) {
  const c = leetcodeContract(id);
  if (!c) return null;
  return {
    // typing is imported by pythonWrapper when building, not shown to the user.
    python: c.pythonTemplate.replace(/^from typing import \*\n+/, ''),
    cpp: getLeetCodeCppTemplate(c.number, c.templates.cpp),
    java: getLeetCodeJavaTemplate(c.number, c.templates.java),
    go: getLeetCodeGoTemplate(c.number, c.templates.go),
  };
}

export function leetcodeSource(
  id: string,
  language: Language,
  code: string,
  memoryKiB: number,
) {
  const c = leetcodeContract(id);
  if (!c) throw new Error('LeetCode adapter unavailable');
  if (language === 'python') {
    const future: string[] = [];
    const body = code
      .split('\n')
      .filter((line) => {
        if (line.startsWith('from __future__ import ')) {
          future.push(line);
          return false;
        }
        return true;
      })
      .join('\n');
    return {
      source:
        future.join('\n') +
        '\n' +
        contracts.support +
        c.pythonWrapper.replace('__CSWORK_USER_SOURCE__', () => body),
    };
  }
  const source =
    language === 'cpp'
      ? buildLeetCodeCpp(c.number, code, c.templates.cpp)
      : language === 'java'
        ? buildLeetCodeJava(c.number, code, c.templates.java)
        : buildLeetCodeGo(c.number, code, c.templates.go);
  const command = language === 'java' ? javaCommand(memoryKiB) : ['./main'];
  return {
    source,
    bridgeSource:
      contracts.support +
      c.nativeBridge.replace('__CSWORK_NATIVE_COMMAND__', () =>
        JSON.stringify(command),
      ),
  };
}
