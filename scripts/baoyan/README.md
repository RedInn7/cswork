# 保研机试题组（by-）加题说明

题组入口：题库 → 「保研机试」tab（`?view=problems&library=by`），公开索引页 `/baoyan`。
题目是标准输入输出题，Python / C++ / Java / Go 都能提交，对已验证账号免费评测。

## 一道题的目录

```
content/baoyan/<id>/
  statement.zh.md   中文题面
  statement.en.md   英文题面（不能出现中文字符）
  problem.py        参考解、用例生成、错误解
  meta.json         出处信息
content/baoyan/schools.json   学校缩写 → 中英文校名（分组顺序就是这个文件里的顺序）
```

### id 规则

`by-<学校缩写>-<年份>-<阶段>-<序号>`，全小写，正则见 `build.ts` 的 `BAOYAN_ID`。

- 学校缩写：纯小写字母（`pku`、`thu`、`sjtu`），必须先登记在 `schools.json`。
- 年份：4 位数字；不详写 `na`。
- 阶段：`camp` 夏令营、`pre` 预推免、`sep` 九月推免、`na` 不详。
- 序号：原卷题号的小写（`a`、`3`）。同校同年同阶段有多个学院各自出卷时，在序号前加学院缩写：`by-pku-2026-camp-ist-a`。
- 两个学院用同一套题时只收录一次。id 发布后不要改（学员的提交记录挂在 id 上）。

### meta.json

```json
{
  "college": { "zh": "计算机学院", "en": "School of Computer Science" },
  "label": "A",
  "kind": "official",
  "origin": { "zh": "百练 OJ 公开题", "en": "public on Bailian OJ" },
  "source": "http://bailian.openjudge.cn/xly2025070401/A/"
}
```

- `college`（必填）、`kind`（必填：`official` 官方原题 / `recalled` 考生回忆版）。
- `label` 原卷题号、`origin` 原题公开在哪里、`source` 原题链接：有就填，没有就省略。
- `timeLimit`（秒，默认 3）、`memoryLimit`（kB，默认 262144）：默认值够用时不要写。
- 不认识的字段会报错。学校、年份、阶段从 id 里取，不在这里重复。

构建时会在题面描述末尾自动加一行出处，不要手写：

> 出处：改编自北京大学 2025 年计算机学院夏令营上机考试 A 题（官方原题，百练 OJ 公开题）。题面与测试数据由 CSWork 重新编写。原题：http://…

### statement.{zh,en}.md

固定结构：一个 `# 标题`，标题下面是题目描述，然后**恰好四个** `## ` 小节，依次是输入、输出、样例说明、提示（小节标题文字随意，顺序固定）。提示小节里每条以 `- ` 开头，中英文条数相同，最多 10 条。解析函数是 `scripts/book-problems/build.ts` 的 `parseStatement`。

- 题面用自己的话重写，不照抄原题文字；背景故事可以换，题意、输入输出格式和数据范围保持与原题一致。样例数据可以沿用。
- 样例的输入输出不写在题面里：`cases()` 的前 `SAMPLES` 条就是公开样例，页面会自动展示。「样例说明」只解释为什么。
- 数据范围写在输入小节。原题没给的范围要自己定一个并写明，然后让用例覆盖到。

### problem.py

沿用书题的约定，由 `scripts/book-problems/run.py` 运行（`python3 -I -S -B`，只能用标准库）：

| 名字 | 含义 |
| --- | --- |
| `LEVEL` | `'简单'` / `'中等'` / `'困难'` |
| `TAGS` | 中文标签列表，如 `['动态规划']` |
| `SAMPLES` | `cases()` 前多少条是公开样例（至少 1，且必须留有隐藏用例） |
| `MAX_N` | 题面写的规模上限；多个上限写成元组 |
| `size(stdin)` | 可选：量出一条用例的规模。默认取输入开头的 `len(MAX_N)` 个整数 |
| `solve(stdin) -> stdout` | 参考解 |
| `cases(rng) -> [stdin, ...]` | 全部用例；`rng` 是按题目 id 播种的 `random.Random`，只能用它取随机数 |
| `wrong_*(stdin) -> stdout` | 至少 2 个常见错误解 |
| `CHECKER` | 可选，默认 `'tokens'`（按空白切分后逐项比较）；浮点答案用 `'float-array'`（首个数是个数，其余误差 1e-5） |

`run.py` 的硬性检查：没有用例超过 `MAX_N`；至少一条**隐藏**用例达到每个 `MAX_N`；每个 `wrong_*` 至少错一条隐藏用例（抛异常也算错）。`build.ts` 另外要求参考解单条用例不超过时限的一半，隐藏用例至少 3 条。

## 本地校验

Node 用 `/opt/homebrew/bin/node`，在仓库根目录执行：

```bash
# 只跑一道题的 Python 部分（最快，写题时反复用）
python3 -I -S -B scripts/book-problems/run.py content/baoyan/<id> | head -c 400

# 校验指定的题（题面解析、meta、schema 都查），不写文件
node --import tsx scripts/baoyan/build.ts <id> [<id> ...]

# 重新生成 content/baoyan/packages.json 和 lib/content/baoyan.json
node --import tsx scripts/baoyan/build.ts

# 提交前
node --import tsx scripts/baoyan/build.ts --check
node --import tsx --test tests/baoyan.test.ts tests/baoyan-ui.test.mjs
```

`content/baoyan/packages.json` 和 `lib/content/baoyan.json` 都是生成文件，**不要手改**，题目内容和这两个文件一起提交。多人并行加题时这两个文件一定会冲突：冲突时不要手工合并，保留双方的题目目录，重新跑一次 `build.ts` 覆盖即可。

上线不需要额外步骤：`deploy/release.sh` 已经调用 `scripts/publish-core-skills.ts`，它会发布 `content/baoyan/packages.json` 里有变化的题。

## 加一道题的最小步骤

1. 学校不在 `schools.json` 里就先加一行。
2. 建目录 `content/baoyan/<id>/`，写 `meta.json`、两份题面、`problem.py`。
3. `build.ts <id>` 通过后，跑不带参数的 `build.ts` 生成两个文件。
4. 跑 `--check` 和两个测试，提交。

前端、发布脚本、前缀登记都不用再动。

## 常见坑

- **抓取文本丢上标**：`10^5` 会变成 `105`、`2^31` 变成 `231`，`≤` 可能丢失。数据范围要按常识和时限核对，拿不准就去原题页面看。
- **空输出**：期望输出不能为空。原题在「没有答案」时什么都不输出的，不适合直接收录，换一道或者确认原题对这种情况有规定的输出。
- **答案不唯一**：只有 `tokens` 和 `float-array` 两种比较方式，没有 special judge。输出任意一组合法方案的题（最短路径输出路径、构造题）要么能证明答案唯一，要么不收。
- **多组样例**：原题把几组样例写在一个框里（「样例1：… 样例2：…」）时，通常每个测试点只有一组数据。在 `cases()` 里把它们拆成几条，`SAMPLES` 设成样例条数。
- **依赖图片的题**不收；原题是英文的照样要写中英两份自己的题面。
- **`MAX_N` 没有被隐藏用例达到**会报错：要么补一条满规模用例，要么把题面的上限写小。
- **Python 参考解太慢**：判题机给所有语言同样的时限。参考解用 Python 跑满规模超过 `timeLimit / 2` 秒时，先优化解法，不行再在 `meta.json` 里调大 `timeLimit`，仍然不行就不要收这道题。
- **错误解要像真人会犯的错**：边界漏判、`<` 写成 `<=`、按字符串排序、贪心代替动态规划、32 位溢出等。别写「输出固定值」这种凑数的。每个错误解上面留一行注释说明错在哪。
- **输入含空格或空行**：`run.py` 会给每条输入补上结尾换行。按行读的题要在题面里写清楚一行里是否可能有空格；`size()` 默认按空白切分取整数，输入不是以整数开头时必须自己写 `size()`。
- **英文题面里不能有中文字符**（测试会查），中文引号、全角括号也算。
- 题面、注释、提交信息里不写任何工具或生成方式的标注。
- 不要改 `db/` 和 `drizzle/` 下的任何文件，`release.sh` 会因此拒绝发布。
