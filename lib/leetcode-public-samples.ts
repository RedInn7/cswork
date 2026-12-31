import { oaArguments, oaFunction } from './oa-function';
import samples from './content/leetcode-public-samples.json';

type DisplaySample = {
  sourceInput: string;
  sourceOutput: string;
  input?: string;
  output?: string;
  outputEn?: string;
  mutated?: boolean;
};

/** Match both sides exactly: edited/new samples must never inherit stale labels. */
export function leetcodePublicSample(
  problemId: string,
  sample: { input: string; expectedOutput: string },
): DisplaySample | undefined {
  const spec = oaFunction(problemId);
  if (spec) {
    const args = oaArguments(spec, sample.input);
    return {
      sourceInput: sample.input,
      sourceOutput: sample.expectedOutput,
      input: spec.params
        .map(({ name }, i) => `${name} = ${JSON.stringify(args[i])}`)
        .join('\n'),
      output: sample.expectedOutput.replace(/\r?\n$/, ''),
    } satisfies DisplaySample;
  }
  const records = (samples as Record<string, DisplaySample[]>)[problemId];
  return records?.find(
    (record) =>
      record.sourceInput === sample.input &&
      record.sourceOutput === sample.expectedOutput,
  );
}
