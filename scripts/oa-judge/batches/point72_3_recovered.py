"""重建 Point72 第三题。仅使用本站独立实现，不执行上游代码。"""
import hashlib
import itertools
import json
import random
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OA = ROOT / 'content/oa-judge'
PID = 'oa-point72-3'
BATCH = 'point72-3-recovered'
SEED = 20261221


def read(path):
    return json.loads((OA / path).read_text())


def write(path, obj):
    dest = OA / path
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + '\n')


def brute(s):
    # 枚举非空子串；每固定一个左端点，右端点逐步向后扩展。
    values = []
    for left in range(len(s)):
        chars = list(s)
        for right in range(left, len(s)):
            chars[right] = chr(97 + (ord(chars[right]) - 98) % 26)
            values.append(''.join(chars))
    return min(values)


def main():
    catalog = read('../oa-master/catalog.json')
    item = next(x for x in catalog['items'] if x['id'] == PID)
    assert item['contentHash'] == '16526a6d14700d2e480ed72d599f9459f2793a9236b7393b779f64bc50102803'
    prior = next(x for x in read('reviews/trading-firms-remaining.json')['items'] if x['id'] == PID)
    package = read(f'packages/{PID}.json')
    spec = package['problem']
    spec.update(description='给定仅含小写英文字母的字符串 s。必须选择一个非空连续子串，将其中每个字符恰好替换为字母表中的前一个字符，a 的前一个字符为 z。求操作一次后能得到的字典序最小的字符串。',
                explanation='cbabc 的前两个字符变为 ba，得到 baabc。对于 aaaa，只修改末位得到 aaaz。leetcode 的全部字符均可减小，得到 kddsbncd。',
                outputLimit=128)
    ref = (OA / 'references' / (PID + '.py')).read_text()
    env = {'__name__': 'reference'}
    exec(ref, env)
    solve = env['solve']
    exhaustive = 0
    for n in range(1, 8):
        for seq in itertools.product('abz', repeat=n):
            s = ''.join(seq)
            assert brute(s) == solve(s)
            exhaustive += 1
    small = ['cbabc', 'aaaa', 'leetcode', 'a', 'b', 'z', 'aa', 'ab', 'ba',
             'az', 'za', 'aaaaz', 'zzza', 'aaaazaaa', 'azaz', 'zbazzz', 'aabaa',
             'bza', 'zzzzzz', 'abbaac', 'abababa', 'abcdefghijklmnopqrstuvwxyz']
    answers = {s: brute(s) for s in small}
    answers.update({'a'*100000:'a'*99999+'z', 'z'*100000:'y'*100000,
                    'a'*99999+'b':'a'*100000})
    assert answers['aaaa'] == 'aaaz'
    assert all(solve(s) == answer for s, answer in answers.items())
    cases = [{'name': f'样例 {i+1}' if i<3 else f'边界 {i-2}', 'input': s+'\n',
              'expectedOutput': t+'\n', 'hidden': i>=3, 'weight': 1}
             for i, (s, t) in enumerate(answers.items())]
    package['cases'] = cases
    script = """const fs=require('fs');const {ojImportSchema}=require('./lib/oj-types.ts');
    process.stdout.write(JSON.stringify(ojImportSchema.parse(JSON.parse(fs.readFileSync(0,'utf8')))))"""
    canonical = subprocess.check_output(['node','--import','tsx','-e',script], cwd=ROOT, input=json.dumps(package).encode())
    checksum = hashlib.sha256(canonical).hexdigest()
    write('packages/'+PID+'.json',json.loads(canonical))
    rng = random.Random(SEED)
    inputs = {}
    while len(inputs)<163:
        s = ''.join(rng.choices('aaabcxyz', k=rng.randint(3,18)))
        if s not in answers:
            inputs[s] = brute(s)
    oracle = [{'input':s+'\n','expectedOutput':t+'\n'} for s,t in inputs.items()]
    write('oracles/'+PID+'.json',oracle)
    mutants = read('mutants/'+PID+'.json')[:2]
    mutants.append({'name':'全为 a 时误以为允许不操作','code':ref.replace("out[-1]='z'","return s")})
    write('mutants/'+PID+'.json',mutants)
    killed = []
    for m in mutants:
        env = {'__name__':'mutant'}
        exec(m['code'],env)
        rejected = [i for i,(s,t) in enumerate(answers.items()) if env['solve'](s)!=t]
        assert rejected
        killed.append({'name':m['name'],'rejectedByCases':rejected})
    for row in cases+oracle:
        assert subprocess.check_output(['python3','-I',str(OA/'references'/(PID+'.py'))],input=row['input'],text=True)==row['expectedOutput']
    editorial = read('editorials/'+PID+'.json')
    entry = dict(id=PID,sourceContentHash=item['contentHash'],packageChecksum=checksum,
                 editorial=editorial['explanation'], authoredSolutions=[{'language':'python','code':ref}])
    write('candidate-batches/'+BATCH+'.json',dict(schemaVersion=1,items=[entry]))
    reason = '枚举每个非空连续区间，aaaa 的十种操作中字典序最小值为 aaaz。原题给出的三种语言解法均只改最后一位，与题意和穷举一致。'
    write('source-evidence/'+BATCH+'.json',dict(schemaVersion=1,upstreamCommit=catalog['source']['commit'],items={PID:dict(url=item['sourceUrl'],contentHash=item['contentHash'],corrections=[dict(input='aaaa',original='zzzz',corrected='aaaz',reason=reason)])}))
    write('resolutions/'+BATCH+'.json',dict(schemaVersion=1,items=[dict(id=PID,batch=BATCH,sourceContentHash=item['contentHash'],previousReason=prior['reason'],reason=reason)]))
    write('validation/'+BATCH+'.json',dict(schemaVersion=1,seed=SEED,problems=[dict(id=PID,oracleCases=len(oracle),uniqueOracleInputs=len(inputs),referenceStdioCases=len(cases)+len(oracle),publicCases=3,hiddenCases=len(cases)-3,exhaustiveDifferentialComparisons=exhaustive,negativeControls=killed,referenceSha256=hashlib.sha256(ref.encode()).hexdigest(),stressMaxLength=100000,localValidationOnly=True)]))
    print(checksum)


if __name__ == '__main__':
    main()
