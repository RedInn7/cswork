from __future__ import annotations

import hashlib
import itertools
import json
import random
import subprocess
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OA = ROOT / "content/oa-judge"
CATALOG = json.loads((ROOT / "content/oa-master/catalog.json").read_text())
ITEM = next(x for x in CATALOG["items"] if x["id"] == "oa-canva-1")
PID = ITEM["id"]
SEED = 20261006
UPSTREAM_COMMIT = "e66f809f4c953bce129f68491726176615db6afc"
RAW_PATH = "web/content/docs/companies/canva.mdx"
RAW_BLOB = "ce892cefabda011684483410a709d0a868cc19df"
PREVIOUS_REASON = "原始页面示例只有“RRR→0”，没有明示目标坐标/起点与允许指令字母以外字符的处理；本批不额外补输入契约。"


def sha(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()


def put_json(path: Path, value: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")


REFERENCE = '''def solve(raw):
    s = raw.strip()
    up = s.count("U")
    down = s.count("D")
    left = s.count("L")
    right = s.count("R")
    return str(2 * (min(up, down) + min(left, right)))

if __name__ == "__main__":
    import sys
    print(solve(sys.stdin.read()))
'''


def independent_brute(s: str) -> int:
    """Enumerate every removable subsequence; accept it only at zero displacement."""
    best = 0
    for mask in range(1 << len(s)):
        bits = mask.bit_count()
        if bits <= best:
            continue
        x = y = 0
        for i, ch in enumerate(s):
            if mask >> i & 1:
                if ch == "U":
                    y += 1
                elif ch == "D":
                    y -= 1
                elif ch == "R":
                    x += 1
                else:
                    x -= 1
        if x == 0 and y == 0:
            best = bits
    return best


_FUNCTIONS: dict[str, object] = {}


def run_code(code: str, s: str) -> str:
    fn = _FUNCTIONS.get(code)
    if fn is None:
        env: dict[str, object] = {"__name__": "candidate"}
        exec(compile(code, "<candidate>", "exec"), env)
        fn = env["solve"]
        _FUNCTIONS[code] = fn
    return str(fn(s))


def main() -> None:
    assert ITEM["contentHash"] == "133da60e5431f4668eaebc1c2216d466bc2697236347f1fb205a79957534a42f"
    evidence = json.loads((OA / "source-evidence/saas-companies-high-confidence.json").read_text())
    evidence_item = next(x for x in evidence["items"] if x["id"] == PID)
    assert evidence_item["gitBlobSha"] == RAW_BLOB
    assert evidence["commit"] == UPSTREAM_COMMIT
    review = json.loads((OA / "reviews/saas-companies-high-confidence.json").read_text())
    prior = next(x for x in review["items"] if x["id"] == PID)
    assert prior["reason"] == PREVIOUS_REASON

    public = ["RRR", "UDLR", "UUDDRL"]
    formal = public + [
        "U", "D", "L", "R", "UD", "LR", "ULDR", "RRDD", "UUDD",
        "L"*200000, "LURUUD", "DDLLUUUR", "UDDLRR",
        "LLRR", "UDUDLRLR", "UUUDDDLRR", "RRRLLLUUUDDD",
        "UUDDDLLRRR", "LRLRUDUD", "U" * 100_000 + "D" * 100_000,
        "R" * 100_000 + "L" * 100_000,
    ]
    rng = random.Random(SEED)
    oracle_strings = public + [
        "".join(rng.choice("UDLR") for _ in range(rng.randint(1, 12)))
        for _ in range(160)
    ]

    started = time.perf_counter()
    oracle_rows = []
    for s in oracle_strings:
        answer = independent_brute(s)
        assert run_code(REFERENCE, s) == str(answer), (s, answer)
        oracle_rows.append({"input": s + "\n", "expectedOutput": str(answer) + "\n"})

    exhaustive_count = 0
    for n in range(1, 8):
        for chars in itertools.product("UDLR", repeat=n):
            s = "".join(chars)
            expected = independent_brute(s)
            actual = run_code(REFERENCE, s)
            assert actual == str(expected), (s, expected, actual)
            removed = int(actual)
            counts = {c: s.count(c) for c in "UDLR"}
            assert removed == 2 * (min(counts["U"], counts["D"]) + min(counts["L"], counts["R"]))
            exhaustive_count += 1

    cases = []
    formal_answers = []
    for i, s in enumerate(formal):
        expected = 2 * (min(s.count("U"), s.count("D")) + min(s.count("L"), s.count("R")))
        formal_answers.append(str(expected))
        cases.append({
            "name": f"样例 {i + 1}" if i < len(public) else f"边界与方向配对 {i - len(public) + 1}",
            "input": s + "\n",
            "expectedOutput": str(expected) + "\n",
            "hidden": i >= len(public),
            "weight": 1,
        })

    mutants = [
        {
            "name": "误将不同轴上的相反符号相互抵消",
            "code": 'def solve(raw):\n s=raw.strip(); return str(2*min(s.count("U")+s.count("R"),s.count("D")+s.count("L")))\n',
        },
        {
            "name": "只处理上下方向，忽略左右方向",
            "code": '''def solve(raw):\n s=raw.strip(); return str(2*min(s.count("U"),s.count("D")))\n''',
        },
        {
            "name": "配对数误当成删除指令数，漏乘二",
            "code": '''def solve(raw):\n s=raw.strip(); return str(min(s.count("U"),s.count("D"))+min(s.count("L"),s.count("R")))\n''',
        },
    ]
    killed = []
    for mutant in mutants:
        rejected = [i for i, s in enumerate(formal) if run_code(mutant["code"], s) != formal_answers[i]]
        assert rejected, mutant["name"]
        killed.append({"name": mutant["name"], "rejectedByCases": rejected})

    editorial = """## 思路

起点无论在哪里，执行完整串后的终点只由净位移决定。删掉某些命令后仍到达同一终点，当且仅当被删命令的合位移为 `(0,0)`。纵向只有 U/D 能互相抵消，最多删 `min(U,D)` 对；横向只有 L/R 能互相抵消，最多删 `min(L,R)` 对。每对删除两条指令，所以答案为 `2 × (min(U,D)+min(L,R))`。

## 正确性证明

任一合法删除集合的纵向位移为零，故其中 U 与 D 数量相等，最多各取原串较少的一方；横向同理，因此删除数不超过公式。反过来，任选 `min(U,D)` 个 U 和同数 D，再任选 `min(L,R)` 个 L 和同数 R 删除，两个坐标方向的净位移均为零，保留指令后的终点与原串相同，达到该上界。因此公式最优。

## 复杂度

一次计数，时间 O(n)，空间 O(1)。

## 验证

163 组独立 oracle 输入使用枚举所有可删除子序列、检查被删命令净位移是否为零；另穷举长度 1..7 的全部 21,844 个方向串。三个正常退出的错误程序均被公开样例/边界用例拒绝。满长度 200,000 的对向与同向输入纳入正式测试。

## 来源说明

原文明确四个按键 U/D/L/R、目标是删除尽可能多指令同时保持终点不变；固定上游题解给出的配对公式与本文证明一致。原文未给 N 上限，本站明确补充 `1≤N≤200000` 作为判题边界。标准输入输出协议也由本站补充。"""

    raw_package = {
        "schemaVersion": 1,
        "problem": {
            "id": PID,
            "courseId": "gomall",
            "lessonId": "00-overview",
            "title": "删除指令后保持终点不变",
            "difficulty": "简单",
            "tags": ["OA", ITEM["companyName"], "字符串", "计数"],
            "description": "控制器只有四个按键：U 向上，D 向下，L 向左，R 向右。给定一串原始移动指令，可以删除任意若干条（不要求连续）。求最多删除多少条，且执行剩余指令后到达的终点与执行原串时相同。指令串长度为 1..200000，字符仅为 U、D、L、R。",
            "input": "一行仅含 U、D、L、R 的非空字符串 s，长度为 1..200000。",
            "output": "输出最多可删除的指令数。",
            "explanation": "样例1只有向右移动，没有能抵消的指令，答案0。样例2中U/D和L/R各能配成一对，可删4条。样例3中U/D能配两对，L/R能配一对，共删6条。",
            "hints": ["删去的指令本身必须有零净位移。", "横纵位移分开统计相反方向的配对数。"],
            "timeLimit": 2,
            "memoryLimit": 65536,
            "outputLimit": 1024,
            "checker": "tokens",
            "languages": ["python", "go", "java", "cpp"],
        },
        "cases": cases,
    }
    schema_script = (
        "const {ojImportSchema}=require('./lib/oj-types.ts');let s='';"
        "process.stdin.setEncoding('utf8');process.stdin.on('data',c=>s+=c);"
        "process.stdin.on('end',()=>process.stdout.write(JSON.stringify(ojImportSchema.parse(JSON.parse(s)))));"
    )
    proc = subprocess.run(
        ["node", "--import", "tsx", "-e", schema_script], cwd=ROOT,
        input=json.dumps(raw_package, ensure_ascii=False), text=True,
        capture_output=True, check=True,
    )
    package = json.loads(proc.stdout)
    canonical = json.dumps(package, ensure_ascii=False, separators=(",", ":"))
    entry = {
        "id": PID,
        "sourceContentHash": ITEM["contentHash"],
        "packageChecksum": sha(canonical),
        "editorial": editorial,
        "authoredSolutions": [{"language": "python", "code": REFERENCE}],
    }
    put_json(OA / "packages" / f"{PID}.json", package)
    ref_path = OA / "references" / f"{PID}.py"
    ref_path.write_text(REFERENCE)
    put_json(OA / "oracles" / f"{PID}.json", oracle_rows)
    put_json(OA / "mutants" / f"{PID}.json", mutants)
    put_json(OA / "editorials" / f"{PID}.json", {
        "schemaVersion": 1, "id": PID, "title": package["problem"]["title"],
        "explanation": editorial, "solutions": [{"language": "python", "code": REFERENCE}],
        "sourceUrl": ITEM["sourceUrl"], "sourceContentHash": ITEM["contentHash"], "author": "CSWork",
    })
    put_json(OA / "candidate-batches" / "canva-1-recovered.json", {
        "schemaVersion": 1, "items": [entry],
    })
    put_json(OA / "source-evidence" / "canva-1-recovered.json", {
        "schemaVersion": 1,
        "upstreamRepository": "https://github.com/RedInn7/OA-Master",
        "upstreamCommit": UPSTREAM_COMMIT,
        "origin": "https://oamaster.com",
        "items": {PID: {
            "url": ITEM["sourceUrl"], "contentHash": ITEM["contentHash"],
            "catalogContentHash": ITEM["contentHash"], "company": ITEM["companyName"],
            "title": ITEM["title"], "path": RAW_PATH, "gitBlobSha": RAW_BLOB,
            "blobVerification": "Fetched raw Canva MDX from the exact upstream commit via GitHub API; git hash-object matched the source-evidence blob SHA.",
            "sourceRule": "The source lists U/D/L/R buttons, says deletions need not be contiguous, and requires the same destination; its original solution gives 2*(min(U,D)+min(L,R)).",
        }},
    })
    resolved_reason = "原题目标可由位移等价定义唯一确定：被删指令合位移为零；四种按钮已在原文列明。本站仅补充标准输入输出协议及 N=1..200000 的判题范围，参考解与独立子集枚举验证通过。"
    put_json(OA / "resolutions" / "canva-1-recovered.json", {
        "schemaVersion": 1,
        "items": [{
            "id": PID, "batch": "canva-1-recovered",
            "sourceContentHash": ITEM["contentHash"], "previousReason": prior["reason"],
            "reason": resolved_reason,
        }],
    })
    stdio_rows = oracle_rows + [
        {"input": case["input"], "expectedOutput": case["expectedOutput"]}
        for case in cases
    ]
    for row in stdio_rows:
        proc = subprocess.run(
            ["python3", "-I", str(ref_path)], cwd=ROOT,
            input=row["input"], text=True, capture_output=True, timeout=2, check=True,
        )
        assert proc.stdout == row["expectedOutput"], (row, proc.stdout)
    put_json(OA / "validation" / "canva-1-recovered.json", {
        "schemaVersion": 1, "seed": SEED,
        "problems": [{
            "id": PID, "oracleCases": len(oracle_rows),
            "uniqueOracleInputs": len({row["input"] for row in oracle_rows}),
            "referenceStdioCases": len(stdio_rows), "publicCases": len(public),
            "hiddenCases": len(cases) - len(public),
            "exhaustiveDifferentialComparisons": exhaustive_count,
            "negativeControls": killed,
            "referenceSha256": sha(REFERENCE),
            "stressMaxLength": 200_000,
            "localValidationOnly": True,
        }],
    })
    print(json.dumps({
        "id": PID, "candidateBatch": "canva-1-recovered",
        "oracleCases": len(oracle_rows), "formalCases": len(cases),
        "exhaustiveDifferentialComparisons": exhaustive_count,
        "negativeControls": killed,
        "elapsedSeconds": round(time.perf_counter() - started, 3),
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
