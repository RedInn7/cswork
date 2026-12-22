"""Generate two OA packs from the archived statements and independently check their answers."""
import hashlib
import itertools
import json
import random
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OA = ROOT / "content/oa-judge"
BATCH = "plaid-rubrik-recovered"
SEED = 12123
rng = random.Random(SEED)
catalog = json.loads((ROOT / "content/oa-master/catalog.json").read_text())
entries, sources, resolutions, validations = [], {}, [], []


def save(kind, name, value):
    target = OA / kind / (name + ".json")
    target.parent.mkdir(exist_ok=True)
    target.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")


def sha(data):
    return hashlib.sha256(data.encode()).hexdigest()


def program(code):
    scope = {"__name__": "test"}
    exec(code, scope)
    return scope["solve"]


def publish(pid, source, evidence, reason, zh, en, tags, reference, errors, examples, oracle, exhaustive):
    item = next(x for x in catalog["items"] if x["id"] == pid)
    old = json.loads((OA / "source-evidence" / (source + ".json")).read_text())
    row = old["items"][pid] if isinstance(old["items"], dict) else next(x for x in old["items"] if x["id"] == pid)
    assert row["catalogContentHash"] == item["contentHash"]
    assert row.get("rawGitBlob", row.get("gitBlobSha")) == evidence
    sources[pid] = {"rawGitBlob": evidence, "sourceUrl": item["sourceUrl"], "reason": reason,
                    "catalogContentHash": item["contentHash"], "sourceCommit": old["commit"]}
    resolutions.append({"id": pid, "batch": BATCH, "sourceContentHash": item["contentHash"],
                        "previousReason": row["reason"], "reason": reason})
    solution = program(reference)
    assert len(set(x for x, _ in examples + oracle)) == len(examples + oracle)
    for raw, answer in examples + oracle:
        assert solution(raw) == answer, (raw[:80], answer[:80], solution(raw)[:80])
    cases = [dict(name="样例 " + str(i + 1) if i < 3 else "边界与组合 " + str(i - 2),
                  input=x, expectedOutput=y + "\n", hidden=i >= 3, weight=1) for i,(x,y) in enumerate(examples)]
    mutants, rejected = [], []
    for name, find, replace in errors:
        code = reference.replace(find, replace)
        mutant = program(code)
        bad = [i for i,(x,y) in enumerate(examples) if mutant(x) != y]
        assert bad
        mutants.append(dict(name=name, code=code))
        rejected.append(dict(name=name, rejectedByCases=bad))
    fields = ("title", "description", "input", "output", "explanation", "hints")
    problem = dict(id=pid, courseId="gomall", lessonId="00-overview", difficulty=tags[0],
                   tags=["OA",item["companyName"],*tags[1:]], **dict(zip(fields,zh)), timeLimit=4,
                   memoryLimit=131072, outputLimit=1024, checker="tokens", languages=["python","java","cpp","go"])
    script = """const {ojImportSchema}=require('./lib/oj-types.ts');
process.stdout.write(JSON.stringify(ojImportSchema.parse(JSON.parse(require('fs').readFileSync(0,'utf8')))))"""
    canonical = subprocess.check_output(["node","--import","tsx","-e",script], cwd=ROOT,
        input=json.dumps(dict(schemaVersion=1,problem=problem,cases=cases)),text=True)
    save("packages",pid,json.loads(canonical))
    save("translations",pid,dict(schemaVersion=1,id=pid,packageChecksum=sha(canonical),en=dict(zip(fields,en))))
    writeup = json.loads((ROOT / "content/oa-master/editorials" / (pid + ".json")).read_text())["explanation"]
    solutions = [dict(language="python",code=reference)]
    entries.append(dict(id=pid,sourceContentHash=item["contentHash"],packageChecksum=sha(canonical),
                        editorial=writeup,authoredSolutions=solutions))
    save("editorials",pid,dict(schemaVersion=1,id=pid,title=zh[0],explanation=writeup,solutions=solutions,
                               sourceUrl=item["sourceUrl"],sourceContentHash=item["contentHash"],author="CSWork"))
    save("mutants",pid,mutants)
    save("oracles",pid,[dict(input=x,expectedOutput=y+"\n") for x,y in oracle])
    path = OA / "references" / (pid + ".py")
    path.write_text(reference)
    for x,y in examples + oracle:
        assert subprocess.check_output(["python3","-I",str(path)],input=x,text=True,timeout=4)==y+"\n"
    validations.append(dict(id=pid,oracleCases=len(oracle), uniqueOracleInputs=len(oracle),
                            publicCases=3,hiddenCases=len(examples)-3,referenceStdioCases=len(examples+oracle),
                            exhaustiveDifferentialComparisons=exhaustive,negativeControls=rejected,
                            referenceSha256=sha(reference)))


DECK = '''def solve(raw):
    n, *cards = map(int, raw.split())
    k = cards.index(1)
    for i in range(n):
        if cards[(i + k) % n] != i + 1:
            return "-1"
    return str(k)

if __name__ == "__main__":
    import sys
    print(solve(sys.stdin.read()))
'''


def deck(cards):
    n = len(cards)
    ordered = list(range(1,n+1))
    result = next((i for i in range(n) if cards[i:]+cards[:i] == ordered),-1)
    return f"{n}\n" + " ".join(map(str,cards)) + "\n",str(result)


def plaid():
    check = program(DECK)
    tested = 0
    for n in range(1,9):
        for perm in itertools.permutations(range(1,n+1)):
            raw, expected = deck(list(perm))
            assert check(raw) == expected
            tested += 1
    formal = [deck(x) for x in [[1,4,2,3],[3,4,5,1,2],[1,2,3],[1],[2,1],[2,1,3],[3,2,1]]]
    for n in [6,7,9,17,23]:
        cards = list(range(1,n+1))
        for i in [1,n//2,n-1]:
            formal.append(deck(cards[i:]+cards[:i]))
        formal.append(deck(cards[::-1]))
    cards = list(range(1,100001))
    for k in [0,1,99999]:
        rotated = cards[-k:]+cards[:-k]
        formal.append(("100000\n"+" ".join(map(str,rotated))+"\n",str(k)))
    cards[-1],cards[-2] = cards[-2],cards[-1]
    formal.append(("100000\n"+" ".join(map(str,cards))+"\n","-1"))
    oracle = []
    for n in range(31,111):
        cards = list(range(1,n+1))
        i = rng.randrange(3,n-2)
        oracle.append(deck(cards[i:]+cards[:i]))
        rng.shuffle(cards)
        oracle.append(deck(cards))
    publish("oa-plaid-2","saas-companies-high-confidence","9a7830ed91760587f401c8a8f1fbfd79fa6ecc59",
        "原文要求最少移动的牌数而非操作次数，允许移动零张。示例及原始解法按左右两段各自保序的循环左移计算。限定非空排列，补充标准输入格式及长度上限。",
        ["把牌堆循环移到升序","牌堆从顶到底是 1 到 n 的一个排列。将顶部连续 k 张牌整体移到底部，两段内部顺序都保持不变，0 ≤ k < n。求能让牌堆从顶到底升序排列的最小 k。",
         "第一行是 n，1 ≤ n ≤ 100000。第二行是从顶到底的 n 个牌号。","输出最小 k，无解输出 -1。",
         "第一组不是循环升序。第二组把顶部 3 张移到底部即可。第三组已经有序，移动 0 张。",["升序时第一张必须是 1。","从这个位置循环读完整副牌。"]],
        ["Rotate a deck into ascending order","The cards from top to bottom form a permutation of 1 through n. Move the top k cards as one block to the bottom, preserving the order within each block, with 0 ≤ k < n. Find the smallest k that sorts the deck in ascending order.",
         "The first line gives n, 1 ≤ n ≤ 100000. The second line lists the n cards from top to bottom.","Print the minimum k or -1 if impossible.",
         "The first deck is not cyclically sorted. Move 3 cards in the second example and 0 in the third.",["The first card must become 1.","Read the entire deck cyclically from that position."]],
        ["简单","数组","模拟"],DECK,[("只找首牌","range(n)","range(1)"),("移动方向写反","str(k)","str((n-k)%n)"),("漏检尾段","range(n)","range(max(1,n-2))")],formal,oracle,tested)


SERUM = '''def solve(raw):
    words = iter(raw.split())
    answers = []
    for _ in range(int(next(words))):
        m = int(next(words))
        s = next(words)
        limits = [int(next(words)) for _ in range(26)]
        counts = [0] * 26
        left = best = 0
        for right, ch in enumerate(s):
            counts[ord(ch)-97] += 1
            while right-left+1 > min(limits[i] for i in range(26) if counts[i]):
                counts[ord(s[left])-97] -= 1
                left += 1
            best = max(best, right-left+1)
        answers.append(str(best))
    return "\\n".join(answers)

if __name__ == "__main__":
    import sys
    print(solve(sys.stdin.read()))
'''


def serum(groups):
    lines, outputs = [str(len(groups))], []
    for s,limits in groups:
        lines += [str(len(s)),s," ".join(map(str,limits))]
        best = 0
        for start in range(len(s)):
            bound = len(s)
            for end in range(start,len(s)):
                bound = min(bound, limits[ord(s[end])-97])
                if end-start+1 > bound:
                    break
                best = max(best,end-start+1)
        outputs.append(str(best))
    return "\n".join(lines)+"\n","\n".join(outputs)


def rubrik():
    tested = 0
    check = program(SERUM)
    for n in range(1,8):
        for chars in itertools.product("ab",repeat=n):
            for x,y in itertools.product(range(1,n+1),repeat=2):
                raw,ans = serum([("".join(chars),[x,y]+[1]*24)])
                assert check(raw)==ans
                tested+=1
    formal = [serum([("aab",[3,2]+[1]*24)]),serum([("abc",[1]*26),("zzz",[3]*26)]),
              serum([("abcaaa",[4,1,4]+[1]*23)]),serum([("z"*1000,[1]*25+[1000])]),
              serum([("ab"*500,[1000,2]+[3]*24)]), serum([("z",[1]*26)])]
    def randcase(size):
        return ("".join(rng.choice("abcdefghijklmnopqrstuvwxyz") for _ in range(size)),
                [rng.randint(1,size+2) for _ in range(26)])
    for n in range(3,25):
        formal.append(serum([randcase(n),randcase(n*3)]))
    formal.append(serum([("a"*1000,[1]*26)]*1000))
    oracle = [serum([randcase(rng.randrange(1,42)) for j in range(1+i%4)]) for i in range(160)]
    publish("oa-rubrik-7","rubrik-capital-remaining","27ce8deadb8ef015ef1db75b5f6f5b1a3dd036c2",
        "按原文约束和输出行数取 n 为组数，m 为每组字符串长度。原始三种语言的函数均接收一个字符串及其 26 项容忍值表，消除了输入段落的符号误写。总长度按约束限制为一百万。",
        ["最长稳定分子链","分子样本是一串小写英文字母，每种字母有一个容忍值。连续子串的长度不超过其中每个字母的容忍值时，该子串稳定。求每组样本中最长的稳定子串长度。",
         "首行是组数 n，1 ≤ n ≤ 100000。每组三行依次为长度 m（1 ≤ m ≤ 1000）、长度为 m 的小写英文串、按字母顺序排列的 26 个容忍值（每个在 1 到 1000 之间）。所有字符串总长度不超过 1000000。",
         "每组输出一行，表示最长稳定子串长度。","第一组中整个串长为 3，最后一个字母只能容忍 2，前两个字母组成稳定子串。",["稳定子串缩短后依然稳定。","只考虑窗口中实际出现的字母。"]],
        ["Longest stable molecular chain","A sample is a string of lowercase English letters. Each letter has a tolerance. A contiguous substring is stable if its length does not exceed the tolerance of any letter it contains. Find the longest stable substring length in each sample.",
         "The first line gives the number of samples n, 1 ≤ n ≤ 100000. Each sample has three lines: its length m (1 ≤ m ≤ 1000), a lowercase English string of length m, and 26 tolerances in alphabetical order (each from 1 to 1000). Total string length is at most 1000000.",
         "Print the longest stable substring length on a separate line for each sample.","In the first example the full string has length 3 but the last letter tolerates only 2. The first two letters form a stable substring.",["Shortening a stable substring keeps it stable.","Consider only letters present in the window."]],
        ["中等","字符串","滑动窗口"],SERUM,[("忽略出现条件"," if counts[i]",""),("只看最大容忍值","min(limits","max(limits"),("只看右端字母","min(limits[i] for i in range(26) if counts[i])","limits[ord(ch)-97]")],formal,oracle,tested)


if __name__ == "__main__":
    plaid()
    rubrik()
    save("candidate-batches",BATCH,dict(schemaVersion=1,items=entries))
    save("source-evidence",BATCH,dict(schemaVersion=1,items=sources))
    save("resolutions",BATCH,dict(schemaVersion=1,items=resolutions))
    save("validation",BATCH,dict(schemaVersion=1,seed=SEED,problems=validations))
