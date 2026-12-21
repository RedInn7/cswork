#!/usr/bin/env python3
"""Roblox 16: direct cross-subtraction oracle vs sorted sums."""
from pathlib import Path
from itertools import product
from collections import Counter
import hashlib, json, random, subprocess, tempfile, time

ROOT = Path(__file__).resolve().parents[3]
OA = ROOT / "content/oa-judge"
PID = "oa-roblox-16"
BATCH = "roblox-16-recovered"
SEED = 20261221
COMMIT = "e66f809f4c953bce129f68491726176615db6afc"
PATH = "fastprep/Roblox/roblox-valid-pairs.md"
HASH = "a99ad8fe3f09380dc4857130d38deb0df60d6b18d71ac97fe0e25baefa883e25"
LOW, HIGH = -2147483648, 2147483647
REFERENCE = r"""#include <algorithm>
#include <cstdio>
#include <vector>
int main() {
    int n;
    if (std::scanf("%d", &n) != 1) return 1;
    std::vector<long long> values(n);
    for (auto &x : values) std::scanf("%lld", &x);
    for (auto &x : values) {
        long long b;
        std::scanf("%lld", &b);
        x += b;
    }
    std::sort(values.begin(), values.end());
    long long answer = 0;
    for (int i = 0; i < n;) {
        int j = i + 1;
        while (j < n && values[j] == values[i]) ++j;
        long long count = j - i;
        answer += count * (count - 1) / 2;
        i = j;
    }
    std::printf("%lld\n", answer);
}
"""
MUTANTS = [
    {"name": name, "language": "cpp", "code": REFERENCE.replace(old, new)}
    for name, old, new in [
        ("把同一位置的和写成差", "x += b;", "x -= b;"),
        ("把一对下标的两个方向都计入答案", " / 2;", ";"),
        ("每组只配对相邻元素", "count * (count - 1) / 2", "count - 1"),
    ]
]
EDITORIAL = """## 把交叉相减变成同一位置相加

对下标 i < j，给等式 a[i] - b[j] = a[j] - b[i] 两边同时加上 b[i] + b[j]，得到 a[i] + b[i] = a[j] + b[j]。这样每个位置只需计算一次和，再将所有和排序。相等的和会形成连续的一段。

例如，第一组输入中，两个数组依次相加得到 3、3、4、4。前两个位置能配对，后两个位置也能配对。不同段之间无法配对。

## 正确性

移项可逆，所以一对下标合法当且仅当对应的和相等。排序只改变这些和的排列顺序，保留了每个和出现的次数。同一段中若有 m 个位置，任选两个不同的位置，都恰有一种方式让较小的下标在前，因此该段贡献 m × (m - 1) / 2 对。每个下标只属于一段，累加各段贡献恰好得到全部合法对数。

## 实现与复杂度

使用 64 位有符号整数计算和及乘积。两个输入均为 2147483647 时，和已超出 32 位有符号整数的范围。先将结果存入宽类型再相加，避免中间步骤溢出。空数组和只有一个元素的数组都返回 0。

排序用时 O(n log n)，扫描用时 O(n)，保存所有和需要 O(n) 空间。
"""
ZH = {
    "title": "Roblox OA #16：统计合法下标对",
    "description": "给定两个长度相同的整数数组 a 和 b。统计满足 i < j 且 a[i] - b[j] = a[j] - b[i] 的下标对 (i, j) 的数量。不同位置即使数值相同，也分别计数。",
    "input": "第一行给出长度 n，0 ≤ n ≤ 65536。第二行给出数组 a 的 n 个整数，第三行给出数组 b 的 n 个整数。每个整数的范围为 [-2147483648, 2147483647]。当 n = 0 时，后两行为空。",
    "output": "输出一个整数，表示合法下标对的数量。",
    "explanation": "样例 1 中，从 1 开始编号，只有 (1, 2) 和 (3, 4) 满足等式。样例 2 中，任意两个不同位置都能配对。样例 3 中没有合法下标对。",
    "hints": [
        "将含有同一个下标的项移到等式的同一侧。",
        "统计每个和的出现次数，考虑如何从同一组中选出两个位置。",
    ],
}
EN = {
    "title": "Roblox OA #16: Count Valid Index Pairs",
    "description": "Given two integer arrays a and b of the same length, count the index pairs (i, j) such that i < j and a[i] - b[j] = a[j] - b[i]. Count different positions separately even if their values are equal.",
    "input": "The first line contains the length n, where 0 ≤ n ≤ 65536. The second line contains the n integers of a. The third line contains the n integers of b. Each integer is in [-2147483648, 2147483647]. When n = 0, the last two lines are empty.",
    "output": "Print the number of valid index pairs as an integer.",
    "explanation": "In example 1, with indices starting at 1, only (1, 2) and (3, 4) satisfy the equation. In example 2, every pair of distinct positions qualifies. In example 3, there are no valid pairs.",
    "hints": [
        "Move the terms with the same index to the same side of the equation.",
        "Count the occurrences of each sum. How many ways can you choose two positions from one group?",
    ],
}


def sha(x):
    return hashlib.sha256(x.encode() if isinstance(x, str) else x).hexdigest()


def put(folder, name, x):
    p = OA / folder / name
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(x, ensure_ascii=False, indent=2) + "\n")


def execute(binary, raw):
    start = time.perf_counter()
    p = subprocess.run(
        [str(binary)], input=raw, text=True, capture_output=True, check=True, timeout=10
    )
    assert not p.stderr
    return p.stdout.strip(), round(time.perf_counter() - start, 5)


def encode(a, b):
    assert len(a) == len(b) <= 65536
    assert all(LOW <= v <= HIGH for v in [*a, *b])
    return f"{len(a)}\n" + " ".join(map(str, a)) + "\n" + " ".join(map(str, b)) + "\n"


def direct(a, b):
    return sum(a[i] - b[j] == a[j] - b[i] for j in range(len(a)) for i in range(j))


def groups(a, b):
    return sum(m * (m - 1) // 2 for m in Counter(x + y for x, y in zip(a, b)).values())


def main():
    started = time.perf_counter()
    raw = subprocess.check_output(["git", "show", f"{COMMIT}:{PATH}"], cwd=ROOT)
    blob = (
        subprocess.check_output(["git", "hash-object", "--stdin"], cwd=ROOT, input=raw)
        .decode()
        .strip()
    )
    source = next(
        x
        for x in json.loads((ROOT / "content/oa-master/catalog.json").read_text())[
            "items"
        ]
        if x["id"] == PID
    )
    assert source["contentHash"] == HASH
    old = next(
        x
        for x in json.loads((OA / "coverage.json").read_text())["items"]
        if x["id"] == PID
    )
    ref = OA / f"references/{PID}.cpp"
    ref.write_text(REFERENCE)
    small = [
        ([2, -2, 5, 3], [1, 5, -1, 1]),
        ([4, 3, 2], [1, 2, 3]),
        ([1, 2], [1, 2]),
        ([], []),
        ([LOW], [HIGH]),
        ([HIGH, HIGH, -1], [HIGH, HIGH, -1]),
        ([LOW, 0], [LOW, 0]),
        ([LOW, HIGH], [HIGH, LOW]),
        ([0] * 5, [0] * 5),
        ([2, 5, 3, 1, 4], [-2, 2, 4, -1, 3]),
        ([1, 1, 1, 1], [3, 1, 3, 3]),
    ]
    assert [direct(*p) for p in small[:3]] == [2, 3, 0]
    rng = random.Random(SEED)
    keys = {encode(*p) for p in small}
    while len(small) < 150:
        n = rng.randint(2, 32)
        p = tuple([rng.randint(-5, 5) for _ in range(n)] for _ in range(2))
        if encode(*p) not in keys:
            small.append(p)
            keys.add(encode(*p))
    oracles = [
        {"input": encode(*p), "expectedOutput": str(direct(*p)) + "\n"} for p in small
    ]
    cases = [
        dict(
            item,
            name=("样例" if i < 3 else "分组测试") + str(i + 1),
            hidden=i >= 3,
            weight=1,
        )
        for i, item in enumerate(oracles[:27])
    ]
    large = []
    n = 65536
    for name, a, b, expected in [
        ("完整长度单组", [HIGH] * n, [HIGH] * n, n * (n - 1) // 2),
        ("完整长度互异", list(range(n)), [LOW] * n, 0),
        (
            "完整长度交错双组",
            [LOW, 0] * (n // 2),
            [LOW, 0] * (n // 2),
            n // 2 * (n // 2 - 1),
        ),
    ]:
        assert groups(a, b) == expected
        cases.append(
            dict(
                name=name,
                input=encode(a, b),
                expectedOutput=str(expected) + "\n",
                hidden=True,
                weight=1,
            )
        )
    with tempfile.TemporaryDirectory(prefix="roblox16-native-") as tmp:
        tmp = Path(tmp)
        binary = tmp / "reference"
        subprocess.run(
            ["c++", "-std=c++20", "-O2", str(ref), "-o", str(binary)], check=True
        )
        exhaustive = 0
        for n in range(4):
            for nums in product([-1, 0, 1], repeat=2 * n):
                a, b = nums[:n], nums[n:]
                expected = direct(a, b)
                assert expected == groups(a, b)
                assert execute(binary, encode(a, b))[0] == str(expected)
                exhaustive += 1
        for item in oracles:
            assert execute(binary, item["input"])[0] == item["expectedOutput"].strip()
        for case in cases:
            actual, elapsed = execute(binary, case["input"])
            assert actual == case["expectedOutput"].strip(), case["name"]
            if case["name"].startswith("完整"):
                large.append(
                    {
                        "name": case["name"],
                        "n": 65536,
                        "inputBytes": len(case["input"]),
                        "expectedOutput": case["expectedOutput"].strip(),
                        "elapsedSeconds": elapsed,
                    }
                )
        print(
            f"{exhaustive} exhaustive, 150 unique oracle, {len(cases)} formal passed",
            flush=True,
        )
        kills = []
        for i, mutant in enumerate(MUTANTS):
            path = OA / f"negative-controls/{PID}-{i+1}.cpp"
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(mutant["code"])
            mb = tmp / f"mutant{i}"
            subprocess.run(
                ["c++", "-std=c++20", "-O2", str(path), "-o", str(mb)], check=True
            )
            rejected = []
            for j, case in enumerate(cases):
                if execute(mb, case["input"])[0] != case["expectedOutput"].strip():
                    rejected.append(j)
            assert rejected
            kills.append(
                {
                    "name": mutant["name"],
                    "rejectedCases": len(rejected),
                    "rejectedCaseIndices": rejected,
                    "normalExitCases": len(cases),
                }
            )
    problem = {
        "id": PID,
        "courseId": "gomall",
        "lessonId": "00-overview",
        "difficulty": "中等",
        "tags": ["数组", "排序", "计数"],
        **ZH,
        "timeLimit": 2,
        "memoryLimit": 262144,
        "outputLimit": 1024,
        "checker": "tokens",
        "languages": ["python", "go", "java", "cpp"],
    }
    script = "const {ojImportSchema}=require('./lib/oj-types.ts');let s='';process.stdin.setEncoding('utf8');process.stdin.on('data',c=>s+=c);process.stdin.on('end',()=>process.stdout.write(JSON.stringify(ojImportSchema.parse(JSON.parse(s)))));"
    normalized = subprocess.run(
        ["node", "--import", "tsx", "-e", script],
        cwd=ROOT,
        input=json.dumps(
            {"schemaVersion": 1, "problem": problem, "cases": cases}, ensure_ascii=False
        ),
        text=True,
        capture_output=True,
        check=True,
    ).stdout
    solutions = [{"language": "cpp", "code": REFERENCE}]
    put("packages", PID + ".json", json.loads(normalized))
    put("oracles", PID + ".json", oracles)
    put("mutants", PID + ".json", MUTANTS)
    put(
        "editorials",
        PID + ".json",
        {
            "schemaVersion": 1,
            "id": PID,
            "title": "排序后按和分组",
            "explanation": EDITORIAL,
            "solutions": solutions,
        },
    )
    put(
        "candidate-batches",
        BATCH + ".json",
        {
            "schemaVersion": 1,
            "items": [
                {
                    "id": PID,
                    "sourceContentHash": HASH,
                    "packageChecksum": sha(normalized),
                    "editorial": EDITORIAL,
                    "authoredSolutions": solutions,
                }
            ],
        },
    )
    put(
        "translations",
        PID + ".json",
        {"schemaVersion": 1, "id": PID, "packageChecksum": sha(normalized), "en": EN},
    )
    put(
        "source-evidence",
        BATCH + ".json",
        {
            "schemaVersion": 1,
            "upstreamCommit": COMMIT,
            "items": {
                PID: {
                    "contentHash": HASH,
                    "catalogContentHash": HASH,
                    "sourceUrl": source["sourceUrl"],
                    "sources": [
                        {"path": PATH, "gitBlobSha": blob, "rawSha256": sha(raw)}
                    ],
                    "upstreamCodeExecuted": False,
                    "rangeDisclosure": "The raw source specifies equal-length int[] arrays and an int result but no numeric bounds. Use the full signed 32-bit value range and 0..65536 elements. 65536 is the largest length for which every possible pair count fits a signed int: 65536 choose 2 = 2147450880, but 65537 choose 2 = 2147516416.",
                    "corrections": [
                        "The raw example reports 6. With one-based pair order 12,13,14,23,24,34 the differences (a[i]-b[j])-(a[j]-b[i]) are 0,-1,-1,-1,-1,0. Thus precisely 2 pairs qualify. The catalog explanation independently groups sums 3,3,4,4 under the same equation. Additional samples 2 and 3 are authored."
                    ],
                }
            },
        },
    )
    put(
        "resolutions",
        BATCH + ".json",
        {
            "schemaVersion": 1,
            "items": [
                {
                    "id": PID,
                    "sourceContentHash": HASH,
                    "batch": BATCH,
                    "previousReason": old["reason"],
                    "reason": "原始题面明确指定交叉相减和下标顺序。直接枚举与按和分组均得到唯一答案，样例按等式计算。",
                }
            ],
        },
    )
    put(
        "validation",
        BATCH + ".json",
        {
            "schemaVersion": 1,
            "seed": SEED,
            "problems": [
                {
                    "id": PID,
                    "oracleCases": len(oracles),
                    "uniqueOracleInputs": len(keys),
                    "publicCases": 3,
                    "hiddenCases": len(cases) - 3,
                    "referenceFormalCases": len(cases),
                    "referenceLanguage": "cpp",
                    "referenceSha256": sha(REFERENCE),
                    "negativeControls": kills,
                    "oracleMethod": "Enumerate i < j by cross-subtraction; cross-check sorted sums and closed-form maximum-length cases.",
                    "exhaustiveSmallDomain": {
                        "cases": exhaustive,
                        "nMin": 0,
                        "nMax": 3,
                        "values": [-1, 0, 1],
                    },
                    "largeBoundaries": large,
                    "subprocessValidation": True,
                    "normalExitChecked": True,
                    "localValidationOnly": True,
                    "elapsedSeconds": round(time.perf_counter() - started, 3),
                }
            ],
        },
    )


if __name__ == "__main__":
    main()
