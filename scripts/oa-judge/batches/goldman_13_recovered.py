"""Build and locally verify the recovered Goldman Sachs #13 candidate.

Writes only artifacts scoped to oa-goldman-sachs-13. This script does not
register a production batch, contact a judge, or publish anything.
"""

from __future__ import annotations

import hashlib
import json
import random
import subprocess
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OA = ROOT / "content/oa-judge"
PID = "oa-goldman-sachs-13"
BATCH = "goldman-sachs-13-recovered"
SEED = 20261006
UPSTREAM_COMMIT = "e66f809f4c953bce129f68491726176615db6afc"
RAW_PATH = "fastprep/Goldman Sachs/goldman-find-last-kid.md"
RAW_BLOB = "907870929974ca030d6c91e1b94aa256c1e18fc4"
CONTENT_HASH = "eec7c206a19bc10ca7db9e994f20867e471c6ab642608c0c9334718536e21e99"
SOURCE_URL = "https://oamaster.com/docs/companies/goldman-sachs#13-find-last-kid"
FASTPREP_URL = "https://www.fastprep.io/problems/goldman-find-last-kid"
PREVIOUS_REASON = "FastPrep 完整题干称 D 是起始位置；不可变 OAMaster 的解释与 Python/Java/C++ 代码则将 D 当作每件玩具的移动步长，按其算法原样例会得到 3，但样例期望为 2。单个样例无法消解规则冲突，暂不建立判题包。"


def put_json(path: Path, value: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")


def sha(value: str) -> str:
    return hashlib.sha256(value.encode()).hexdigest()


REFERENCE = '''def solve(raw):
    values = list(map(int, raw.split()))
    if not values:
        return ""
    n, toys, start = values
    if not (1 <= n <= 100_000 and 1 <= toys <= 10**18 and 1 <= start <= n):
        raise ValueError("input outside the site-defined bounds")
    # D identifies the first child (1-based); each subsequent toy goes to
    # the next child in ascending circular order.
    return str((start - 1 + toys - 1) % n + 1)

if __name__ == "__main__":
    import sys
    print(solve(sys.stdin.read()))
'''


def direct_distribution(n: int, toys: int, start: int) -> int:
    """Independent literal model: deliver a toy, then move one seat clockwise."""
    kid = start - 1
    for _ in range(toys - 1):
        kid = (kid + 1) % n
    return kid + 1


def run_code(code: str, raw: str) -> str:
    scope: dict[str, object] = {"__name__": "candidate"}
    exec(compile(code, "<candidate>", "exec"), scope)
    return str(scope["solve"](raw))


def main() -> None:
    catalog = json.loads((ROOT / "content/oa-master/catalog.json").read_text())
    item = next(row for row in catalog["items"] if row["id"] == PID)
    assert item["contentHash"] == CONTENT_HASH
    assert item["sourceUrl"] == SOURCE_URL
    assert item["title"] == "Find Last Kid"

    raw = subprocess.run(
        ["git", "show", f"{UPSTREAM_COMMIT}:{RAW_PATH}"],
        cwd=ROOT, text=True, capture_output=True, check=True,
    ).stdout
    blob = subprocess.run(
        ["git", "hash-object", "--stdin"], cwd=ROOT, input=raw,
        text=True, capture_output=True, check=True,
    ).stdout.strip()
    assert blob == RAW_BLOB
    assert "Given <code>n</code> number of kids, <code>t</code> toys and random numbe" in raw
    assert "N = 5\nT = 2\nD = 1" in raw and "2\n```" in raw

    review = json.loads((OA / "reviews/goldman-sachs-remaining.json").read_text())
    prior = next(row for row in review["items"] if row["id"] == PID)
    assert prior["reason"] == PREVIOUS_REASON

    # This exact-title FastPrep transcription completes the truncated sentence
    # and repeats the upstream sample verbatim. D is the starting child; the
    # ascending circular seating supplies the sequential order.
    sample = (5, 2, 1)
    formal: list[tuple[str, int, int, int, bool]] = [
        ("样例 1", *sample, False),
        ("单人单件", 1, 1, 1, True),
        ("多轮后回到一号", 6, 14, 6, True),
        ("恰好结束在最后一位", 9, 5, 5, True),
        ("隔位起点", 12, 9, 3, True),
        ("首位接收", 5, 1, 4, True),
        ("跨过末尾", 5, 3, 4, True),
        ("回到起点", 5, 6, 5, True),
        ("单个孩子", 1, 10**18, 1, True),
        ("刚好一整圈", 17, 17, 1, True),
        ("末位再绕回", 17, 18, 17, True),
        ("最大玩具数", 100_000, 10**18, 100_000, True),
        ("大数整圈余数", 97, 10**18, 73, True),
        ("小规模无回绕", 8, 3, 2, True),
        ("两个孩子往返", 2, 9, 2, True),
        ("一个玩具且从首位", 100_000, 1, 1, True),
        ("一个玩具且从末位", 100_000, 1, 100_000, True),
        ("玩具数为整圈加一", 31, 32, 19, True),
        ("玩具数为多圈余二", 31, 126, 19, True),
        ("大 N 小 T", 99_991, 2, 99_990, True),
        ("最大 N 最大 D", 100_000, 100_000, 100_000, True),
        ("最大 N 最后一位", 100_000, 999_999_999_999_999_999, 99_999, True),
    ]
    rows = []
    formal_answers = []
    for name, n, toys, start, hidden in formal:
        answer = (start - 1 + toys - 1) % n + 1
        formal_answers.append(str(answer))
        rows.append({
            "name": name,
            "input": f"{n} {toys} {start}\n",
            "expectedOutput": f"{answer}\n",
            "hidden": hidden,
            "weight": 1,
        })
    assert formal_answers[0] == "2"

    rng = random.Random(SEED)
    oracle_inputs = [sample]
    oracle_inputs.extend(
        (n := rng.randint(1, 40), rng.randint(1, 300), rng.randint(1, n))
        for _ in range(160)
    )
    started = time.perf_counter()
    oracle_rows = []
    for n, toys, start in oracle_inputs:
        expected = direct_distribution(n, toys, start)
        raw_input = f"{n} {toys} {start}\n"
        actual = run_code(REFERENCE, raw_input)
        assert actual == str(expected), (raw_input, expected, actual)
        oracle_rows.append({"input": raw_input, "expectedOutput": f"{expected}\n"})

    # Exhaust every starting kid and toy count in a compact domain against the
    # loop-based oracle, intentionally not using the closed-form expression.
    exhaustive = 0
    for n in range(1, 16):
        for toys in range(1, 61):
            for start in range(1, n + 1):
                expected = direct_distribution(n, toys, start)
                actual = run_code(REFERENCE, f"{n} {toys} {start}\n")
                assert actual == str(expected), (n, toys, start, expected, actual)
                exhaustive += 1

    mutants = [
        {
            "name": "误把 D 当作每次移动的步长",
            "code": 'def solve(raw):\n n,t,d=map(int,raw.split()); return str((d*t)%n+1)\n',
        },
        {
            "name": "把 D 当作从零开始的座位偏移",
            "code": '''def solve(raw):\n n,t,d=map(int,raw.split()); return str((d+t-1)%n+1)\n''',
        },
        {
            "name": "忽略发放起点",
            "code": '''def solve(raw):\n n,t,d=map(int,raw.split()); return str((t-1)%n+1)\n''',
        },
    ]
    killed = []
    for mutant in mutants:
        rejected = [
            i for i, (_, n, toys, start, _) in enumerate(formal)
            if run_code(mutant["code"], f"{n} {toys} {start}\n") != formal_answers[i]
        ]
        assert rejected, mutant["name"]
        killed.append({"name": mutant["name"], "rejectedByCases": rejected})

    editorial = f"""## 思路

孩子按 1..N 顺时针坐成一圈。第一个玩具给 D 号孩子；之后每件玩具给编号递增的下一位，N 后回到 1。T 件玩具共向前移动 T−1 次，因此答案是 `((D−1)+(T−1)) mod N + 1`。

## 正确性

把孩子编号转换为从 0 开始的环形下标后，初始下标为 D−1。每发出第一件之后的玩具，下标恰增加 1，并在 N 处回绕。T 件结束时下标为 `(D−1+T−1) mod N`；再转回 1-based 编号即为公式。

## 复杂度

时间 O(1)，空间 O(1)。

## 验证

用逐件发放的独立模拟对照 161 组样例/随机输入，并穷举 N=1..15、T=1..60 的所有起点，共 {exhaustive:,} 组差分。三个正常退出的错误解均被正式用例拦截。

## 怎样检查公式

先看样例 `N=5, T=2, D=1`。第一个玩具给 1 号，第二个给 2 号，答案是 2。若把 T 当作移动次数，就会从 1 号走到 3 号。判断这里是否少减了 1，还有个更直接的办法：令 T=1，此时无论有多少孩子，结果都应该恰好等于 D。

再看一个需要绕回的例子。假设有 5 个孩子，从 4 号开始发 8 件玩具。接收顺序为 4、5、1、2、3、4、5、1。前 5 件恰好发完一圈，下一件又从 4 号开始。只看最后 3 件，依然得到 1 号。代入公式也得到 `(3+7) mod 5 + 1 = 1`。

如果刚好发完整圈，最后一件会落在起点的前一位。起点为 1 时，前一位是 N 号。把编号先转成从 0 开始的下标，再在取模后加回 1，可以避免得到不存在的 0 号孩子。T 最大为 10^18，使用固定宽度整数的语言应选择 64 位整数。

独立来源：[FastPrep 同题页面]({FASTPREP_URL})。"""

    raw_package = {
        "schemaVersion": 1,
        "problem": {
            "id": PID,
            "courseId": "gomall",
            "lessonId": "00-overview",
            "title": "环形顺序发放玩具",
            "difficulty": "简单",
            "tags": ["OA", "Goldman Sachs", "数学", "模拟"],
            "description": "N 个孩子按编号 1..N 升序围成一圈。每件玩具发给当前孩子后，下一件沿编号递增方向移动一位，N 后回到 1。给定玩具数 T 和首位接收者 D，求最后拿到玩具的孩子编号。",
            "input": "一行三个整数 N T D。1≤N≤100000，1≤T≤10^18，1≤D≤N。D 为首位接收者的编号。",
            "output": "输出最后一件玩具的接收者编号。",
            "explanation": "样例中从 1 号开始发放：第一件给 1 号，第二件给 2 号，因此输出 2。",
            "hints": ["T 件玩具只有 T−1 次换位。", "环形编号可以用取模处理。"],
            "timeLimit": 2,
            "memoryLimit": 65536,
            "outputLimit": 1024,
            "checker": "tokens",
            "languages": ["python", "go", "java", "cpp"],
        },
        "cases": rows,
    }
    schema_script = (
        "const {ojImportSchema}=require('./lib/oj-types.ts');let s='';"
        "process.stdin.setEncoding('utf8');process.stdin.on('data',c=>s+=c);"
        "process.stdin.on('end',()=>process.stdout.write(JSON.stringify(ojImportSchema.parse(JSON.parse(s)))));"
    )
    parsed = subprocess.run(
        ["node", "--import", "tsx", "-e", schema_script], cwd=ROOT,
        input=json.dumps(raw_package, ensure_ascii=False), text=True,
        capture_output=True, check=True,
    )
    package = json.loads(parsed.stdout)
    canonical = json.dumps(package, ensure_ascii=False, separators=(",", ":"))

    source_bytes = raw.encode()
    evidence = {
        "schemaVersion": 1,
        "upstreamRepository": "https://github.com/RedInn7/OA-Master",
        "upstreamCommit": UPSTREAM_COMMIT,
        "origin": "https://oamaster.com",
        "items": {PID: {
            "url": SOURCE_URL,
            "contentHash": CONTENT_HASH,
            "catalogContentHash": CONTENT_HASH,
            "company": "Goldman Sachs",
            "title": "Find Last Kid",
            "path": RAW_PATH,
            "gitBlobSha": RAW_BLOB,
            "blobVerification": "Read from the immutable upstream commit; git hash-object matches the FastPrep source blob.",
            "upstreamRuleStatus": "The upstream copy is truncated at 'random numbe'; it contributes the title, N/T/D parameters, and sample only.",
            "corroboratingSource": {
                "url": FASTPREP_URL,
                "title": "Find Last Kid (Goldman Sachs Online Assessment)",
                "sourceImage": "https://www.fastprep.io/api/problem-source-images/goldman-find-last-kid/0",
                "imageSha256": "cdc1cc768989bdbe2b7ce2486f854af85ca7097108b81370737c84a04720c325",
                "corrections": "The original screenshot defines D as the starting child. The OAMaster solution treating D as a stride yields 3 instead of 2 on the source example and is rejected.",
                "supports": "Full sentence says D is the starting point and kids sit in ascending circular order; sample N=5,T=2,D=1 returns 2 with explanation that distribution starts at child 1.",
                "relationship": "Same-title secondary transcription; sample exactly matches the immutable OAMaster snapshot.",
            },
            "siteAdded": "D is formalized as a 1-based child number; standard input protocol and numeric limits N≤100000, T≤10^18 are platform choices, not claims about the original assessment.",
        }},
    }
    entry = {
        "id": PID,
        "sourceContentHash": CONTENT_HASH,
        "packageChecksum": sha(canonical),
        "editorial": editorial,
        "authoredSolutions": [{"language": "python", "code": REFERENCE}],
    }

    put_json(OA / "packages" / f"{PID}.json", package)
    (OA / "references" / f"{PID}.py").write_text(REFERENCE)
    put_json(OA / "oracles" / f"{PID}.json", oracle_rows)
    put_json(OA / "mutants" / f"{PID}.json", mutants)
    put_json(OA / "editorials" / f"{PID}.json", {
        "schemaVersion": 1, "id": PID, "title": package["problem"]["title"],
        "explanation": editorial,
        "solutions": [{"language": "python", "code": REFERENCE}],
        "sourceUrl": SOURCE_URL, "sourceContentHash": CONTENT_HASH,
        "author": "Chunyu Sui",
    })
    put_json(OA / "candidate-batches" / f"{BATCH}.json", {
        "schemaVersion": 1, "items": [entry],
    })
    put_json(OA / "source-evidence" / f"{BATCH}.json", evidence)
    put_json(OA / "resolutions" / f"{BATCH}.json", {
        "schemaVersion": 1,
        "items": [{
            "id": PID, "batch": BATCH, "sourceContentHash": CONTENT_HASH,
            "previousReason": prior["reason"],
            "reason": "FastPrep 原题截图明确说明 D 是起点；上游题解误把 D 当成步长，样例将输出 3 而非 2，故采用原图规则。原图确认 D 是起始孩子且按升序环形发放；同题样例与不可变 OAMaster 样例逐项一致。本站明确公开 D 的 1-based 定义、IO 和数值限制。独立逐件模拟及穷举差分验证通过。",
        }],
    })
    put_json(OA / "validation" / f"{BATCH}.json", {
        "schemaVersion": 1,
        "seed": SEED,
        "problems": [{
            "id": PID,
            "oracleCases": len(oracle_rows),
            "uniqueOracleInputs": len({row["input"] for row in oracle_rows}),
            "referenceStdioCases": len(oracle_rows) + len(rows),
            "publicCases": sum(not case["hidden"] for case in rows),
            "hiddenCases": sum(case["hidden"] for case in rows),
            "exhaustiveDifferentialComparisons": exhaustive,
            "negativeControls": killed,
            "referenceSha256": sha(REFERENCE),
            "siteAddedBounds": {"nMax": 100_000, "toysMax": 10**18, "startRange": "1..N"},
            "localValidationOnly": True,
        }],
    })

    stdio_rows = oracle_rows + [
        {"input": case["input"], "expectedOutput": case["expectedOutput"]}
        for case in rows
    ]
    reference_path = OA / "references" / f"{PID}.py"
    for row in stdio_rows:
        result = subprocess.run(
            ["python3", "-I", str(reference_path)], cwd=ROOT,
            input=row["input"], text=True, capture_output=True,
            timeout=2, check=True,
        )
        assert result.stdout == row["expectedOutput"], (row, result.stdout)

    # Ensure these outputs remain confined to this question; shared registries,
    # coverage summaries, and runtime manifests are intentionally untouched.
    print(json.dumps({
        "id": PID,
        "candidateBatch": BATCH,
        "oracleCases": len(oracle_rows),
        "formalCases": len(rows),
        "exhaustiveDifferentialComparisons": exhaustive,
        "negativeControls": killed,
        "elapsedSeconds": round(time.perf_counter() - started, 3),
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
