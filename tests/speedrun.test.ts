import test from 'node:test';
import assert from 'node:assert/strict';
import { ROUTE_SECTIONS } from '../lib/route-stops';
import { seededRandom } from '../lib/mock-oa';
import {
  distractors,
  firstParagraph,
  groupIndex,
  stopCode,
} from '../lib/speedrun';

void test('distractors come from anywhere in the answer\'s group, borrowing the nearest outsiders only when it is small', () => {
  for (const group of ROUTE_SECTIONS.filter((g) => g.slugs.length >= 4))
    for (const slug of group.slugs) {
      const seen = new Set<string>();
      for (let seed = 1; seed <= 200; seed++) {
        const near = distractors(slug, seededRandom(seed));
        assert.equal(near.every((s) => group.slugs.includes(s) && s !== slug), true);
        near.forEach((s) => seen.add(s));
      }
      assert.equal(seen.size, group.slugs.length - 1, `${slug}: every sibling shows up, not just the nearest three`);
    }
  // Backtracking has three stops: both siblings plus the nearest stop outside it.
  const outside = new Set<string>();
  for (let seed = 1; seed <= 40; seed++) {
    const back = distractors('backtracking-strings', seededRandom(seed));
    assert.equal(back.includes('backtracking-enumeration') && back.includes('backtracking-constraints'), true);
    outside.add(back.find((s) => !s.startsWith('backtracking-'))!);
  }
  assert.deepEqual([...outside].sort(), ['dp-foundations', 'graph-spanning-tree'], 'equidistant outsiders take turns');
});

void test('away from the group ends, the stop numbers do not give away which choice is right', () => {
  for (const group of ROUTE_SECTIONS.filter((g) => g.slugs.length >= 5))
    for (const slug of group.slugs.slice(1, -1)) {
      const places = new Set<number>();
      for (let seed = 1; seed <= 200; seed++) {
        const choices = [slug, ...distractors(slug, seededRandom(seed))];
        places.add(choices.map(stopCode).sort().indexOf(stopCode(slug)));
      }
      assert.equal(places.size > 1, true, `${slug}: the answer always sits at place ${[...places]}`);
    }
});

void test('stop codes and groups follow the Line 500 order', () => {
  assert.equal(stopCode('array-foundations'), '01');
  assert.equal(stopCode('bits-math'), '35');
  assert.equal(stopCode('nope'), '--');
  assert.equal(groupIndex('linked-list'), 1);
  assert.equal(groupIndex('nope'), -1);
});

void test('firstParagraph keeps the opening prose and trims long ones at a sentence end', () => {
  assert.equal(
    firstParagraph('![fig](https://x/y.png)\n\n给你一个数组 `nums` 。\n\n**示例 1：**'),
    '给你一个数组 `nums` 。',
  );
  assert.equal(firstParagraph('# Title\n\nGiven an array.\n\nExample'), 'Given an array.');
  assert.equal(firstParagraph(''), '');
  const long = 'First sentence is here. ' + 'x'.repeat(400);
  assert.equal(firstParagraph(long, 60), 'First sentence is here.');
  const noStop = 'y'.repeat(200);
  assert.equal(firstParagraph(noStop, 50), 'y'.repeat(50) + '…');
});
