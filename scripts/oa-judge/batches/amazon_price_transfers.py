"""Rebuild the two exact, bounded price transfer exercises from the catalog."""
import hashlib
import itertools
import json
import random
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OA = ROOT / 'content/oa-judge'
BATCH = 'amazon-price-transfers'
SEED = 20261221
CATALOG = json.loads((ROOT / 'content/oa-master/catalog.json').read_text())
REF = '''def solve(raw):
    n,k,d,*a = map(int,raw.split())
    start=tuple(sorted(a))
    total=sum(a)
    q,r=divmod(total,n)
    if d==1 and r:
        return -1
    if start[-1]-start[0]<d:
        return 0
    # Any valid interval contains the mean.
    windows=[(lo,lo+d-1) for lo in range(q+(r>0)-d+1,q+1)]
    def lower(state):
        best=10**6
        for lo,hi in windows:
            incoming=outgoing=0
            for value in state:
                if value<lo:
                    incoming+=(lo-value+k-1)//k
                if value>hi:
                    outgoing+=(value-hi+k-1)//k
            best=min(best,max(incoming,outgoing))
        return best
    # Transfer to the floor/ceiling split; every unit costs at most one step.
    upper=sum(max(0,q+(i>=n-r)-x) for i,x in enumerate(start))
    def search(state,left):
        if state[-1]-state[0]<d:
            return True
        if left<=seen.get(state,-1) or lower(state)>left:
            return False
        seen[state]=left
        for i in range(n):
            for j in range(n-1,-1,-1):
                if i==j:
                    continue
                for t in range(1,k+1):
                    b=list(state)
                    b[i]+=t
                    b[j]-=t
                    if search(tuple(sorted(b)),left-1):
                        return True
        return False
    seen={}
    for steps in range(lower(start),upper):
        if search(start,steps):
            return steps
    return upper

if __name__=='__main__':
    import sys
    print(solve(sys.stdin.read()))
'''

def brute(raw):
    # Unordered prices are NOT merged here: preserve all labelled positions.
    n,k,d,*a=map(int,raw.split())
    if d==1 and sum(a)%n: return -1
    layer={tuple(a)}
    visited=set(layer)
    for steps in itertools.count():
        if any(max(s)-min(s)<d for s in layer): return steps
        fresh=set()
        for s in layer:
            for i,j in itertools.permutations(range(n),2):
                for p in range(1,k+1):
                    b=list(s)
                    b[i]+=p
                    b[j]-=p
                    if tuple(b) not in visited: fresh.add(tuple(b))
        visited.update(fresh)
        layer=fresh

def fn(code):
    g={'__name__':'local'}
    exec(code,g)
    return g['solve']

def fmt(a,k,d):
    return f"{len(a)} {k} {d}\n"+' '.join(map(str,a))+'\n'

def put(path,data):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')

def sha(s):
    return hashlib.sha256(s.encode()).hexdigest()

def build(num):
    pid='oa-amazon-'+str(num)
    item=next(x for x in CATALOG['items'] if x['id']==pid)
    part='c' if num==73 else 'n'
    prior=next(x for x in json.loads((OA/f'reviews/amazon-remaining-{part}.json').read_text())['items'] if x['id']==pid)
    low=2 if num==73 else 1
    rng=random.Random(SEED+num)
    public=[([1,5,9,11],4,2),([1,4,6],1,2),([4,4,14,14,14],20,2)] if num==289 else [([4,4,14,14,14],20,2),([1,5,9,11],4,2),([2,3],1,2)]
    formal=public+[
        ([1],1,low),([1,14],1,low),([1,1,6,4],10,low),([1,1,1,14,14],1,low),
        ([14,14,14,1,1],20,2),([14,14,14,14,14],20,20),([1,14,1],1,13),
        ([1,1,6],1,2),([2,3,7,12],7,low),([1,5,7,12],2,2),([1,8,14,14,14],2,low),
        ([1,1,1,11,11],1,low),([2,1,8,10,9],3,low),([7,9],4,2),([14,13,14,14,1],2,3),
    ]
    while len(formal)<28:
        t=([rng.randint(1,14) for _ in range(5)],rng.randint(1,9),rng.randint(low,6))
        if t not in formal: formal.append(t)
    solve=fn(REF)
    oracle=[]
    small=[fmt(a,k,d) for n in (1,2,3) for a in itertools.product(range(1,6),repeat=n) for k in (1,2) for d in range(low,5)]
    rng.shuffle(small)
    for raw in small:
        expected=brute(raw)
        assert solve(raw)==expected,(raw,expected)
        if len(oracle)<160 and raw not in [fmt(*x) for x in formal]:
            oracle.append({'input':raw,'expectedOutput':str(expected)+'\n'})
    cases=[]
    for i,x in enumerate(formal):
        raw=fmt(*x)
        answer=solve(raw)
        if i<3:
            assert answer==([3,2,4] if num==289 else [4,3,0])[i]
        cases.append(dict(name=('样例 '+str(i+1) if i<3 else '转账边界 '+str(i-2)),input=raw,expectedOutput=str(answer)+'\n',hidden=i>=3,weight=1))
    assert len(set(c['input'] for c in cases))==len(cases)
    mutants=[
        dict(name='仅估计最大最小值之差',code='def solve(raw):\n n,k,d,*a=map(int,raw.split());return max(0,(max(a)-min(a)-d+2*k)//(2*k))\n'),
        dict(name='只使用供需次数下界',code=REF.replace('    seen={}', '    return lower(start)\n    seen={}')),
        dict(name='把严格小于改成不超过',code=REF.replace('    start=','    d+=1\n    start=')),
    ]
    killed=[]
    for m in mutants:
        incorrect=fn(m['code'])
        rejected=[j for j,c in enumerate(cases) if incorrect(c['input'])!=int(c['expectedOutput'])]
        assert rejected,m['name']
        killed.append(dict(name=m['name'],rejectedByCases=rejected))
    print(pid, [c['expectedOutput'].strip() for c in cases],flush=True)
    example='价格 4 4 14 14 14 的平均值是 10。当 d=2 时必须全部等于 10。每个低价需要 6，每个高价提供 4，至少要 4 次。'
    notes='''## 从总和推导目标区间

每次调整的增量和减量相同，因此总价不变。价格是整数，如果最终的最小值为 L，所有价格都必须落在 [L,L+d-1] 内。这个区间必然包含总价除以商品个数得到的平均值。枚举所有包含平均值的整数区间，就不会漏掉可行终点。如果 d 等于一而总价不能整除商品个数，所有价格无法相等，直接输出负一。其余情况都可以把价格分配到平均值的下取整和上取整两种值，且保持总和不变。

## 估计还要调整几次

固定一个目标区间。对每个低于下界的价格，计算它与下界之间的差，将差除以单次上限并向上取整，得到至少要接收几次。所有这类次数相加，是因为每一步只能提高一个价格。对高于上界的价格同理计算至少需要的付出次数。一次操作同时包含接收和付出，所以两者取较大值。再对所有区间取最小值，就得到不会高估的下界。

这个下界有时不够紧。例如两个商品各缺六元，三个商品各多四元。即使单次上限很大，三次转账也要求每个付出者只转一次，接收者拿到的金额只能是四的倍数，无法恰好收到六元。把其中一笔四元拆成两笔各两元，另外两笔各四元分别转给两方，四步即可完成。

## 正确性证明

将排序后的数组作为状态，因为任意两个下标都可选择，交换商品编号不影响最优步数。先用平均值的上下取整给每个商品指定一个目标，从有余量的商品每次转一元给有缺口的商品，缺口总额就是可行上界。从下界开始逐次增加搜索预算，每一步枚举所有不同下标和允许金额，不限制中间价格的正负。若下界超出剩余步数就停止搜索。对同一状态，已经用更大预算搜索过就不必重复。若搜索途中重新遇到祖先状态，删去中间的环不会影响可达性。第一次可行的步数就是最优解。

## 复杂度

设实际扩展状态次数为 V，不同状态数为 M，最大搜索深度为 H。每次扩展有至多 n(n−1)k 个分支，排序及检查下界各需 O(n log n) 与 O(nd) 时间。总时间为 O(V n² k (n log n + nd))，空间为 O((M+H)n)。搜索在最坏情况下呈指数增长。'''
    en='''## Bound the final interval

Total price is conserved. Every solution fits inside an integer interval [L,L+d-1] containing the mean. If d is one and the sum is not divisible by the number of products, no such interval exists. Otherwise, assign the floor or ceiling of the mean to each product so the sum stays fixed. Moving one unit at a time from a surplus product to a deficient one gives a feasible upper bound equal to the sum of the deficits.

## Count unavoidable transfers

For a fixed interval, each price below its lower endpoint needs at least its deficit divided by k, rounded up, incoming transfers. Add these counts because a single operation raises only one price. Repeat for prices above the upper endpoint. Take the larger of the two totals because a transfer can serve both sides. The minimum over intervals is a lower bound. It can be loose. Two deficits of six and three surpluses of four require at least four operations, since three unsplit payments of four cannot provide exactly six to either recipient.

## Find the minimum

Search with increasing budgets between the bounds. Each step tries every ordered pair of distinct products and every allowed amount. Sorting the state preserves reachability because relabelling products changes no move. Discard branches whose lower bound exceeds the remaining budget. A state already explored with at least this much budget needs no second visit. Returning to an ancestor is also unnecessary because the cycle can be removed. The first feasible budget is optimal.

## Complexity

For V expansions, M distinct states and depth H, time is O(V n² k (n log n + nd)) and space is O((M+H)n). The search can be exponential.'''
    problem=dict(id=pid,courseId='gomall',lessonId='00-overview',
        title='将商品价格极差降到阈值以下' if num==73 else '调整库存价格的最少次数',difficulty='困难',
        tags=['OA','Amazon','搜索','剪枝'],
        description='给定 n 个商品的整数价格。每次选择两个不同下标，把一个价格提高 p，另一个降低 p，其中 p 为 1 到 k 的整数。求使最高价与最低价之差严格小于 d 的最少操作次数。',
        input=f'首行给出 n k d，第二行给出 n 个整数价格。1 ≤ n ≤ 5，1 ≤ k ≤ 20，{low} ≤ d ≤ 20，初始价格为 1 到 14 的整数。',
        output='输出最少操作次数。若无法达到目标，输出 -1。',
        explanation=example,hints=['总价不变，最终价格区间必须包含平均值。','枚举步数，按必须接收与付出的次数剪枝。'],
        timeLimit=3,memoryLimit=131072,outputLimit=1024,checker='tokens',languages=['python','go','java','cpp'])
    parse="""const {ojImportSchema}=require('./lib/oj-types.ts');let s='';
    process.stdin.setEncoding('utf8');process.stdin.on('data',c=>s+=c);
    process.stdin.on('end',()=>process.stdout.write(JSON.stringify(ojImportSchema.parse(JSON.parse(s)))));"""
    raw=json.dumps(dict(schemaVersion=1,problem=problem,cases=cases),ensure_ascii=False)
    canonical=subprocess.check_output(['node','--import','tsx','-e',parse],input=raw,cwd=ROOT,text=True)
    checksum=sha(canonical)
    solutions=[dict(language='python',code=REF)]
    entry=dict(id=pid,sourceContentHash=item['contentHash'],packageChecksum=checksum,editorial=notes,authoredSolutions=solutions)
    put(OA/'packages'/f'{pid}.json',json.loads(canonical))
    put(OA/'oracles'/f'{pid}.json',oracle)
    put(OA/'mutants'/f'{pid}.json',mutants)
    put(OA/'editorials'/f'{pid}.json',dict(schemaVersion=1,id=pid,title=problem['title'],explanation=notes,solutions=solutions,
        sourceUrl=item['sourceUrl'],sourceContentHash=item['contentHash'],author='CSWork'))
    put(ROOT/'content/oa-master/editorials'/f'{pid}.json',dict(id=pid,explanation=notes,explanationEn=en,solutions=[]))
    path=OA/'references'/f'{pid}.py'
    path.write_text(REF)
    for c in cases+oracle:
        assert subprocess.check_output(['python3','-I',str(path)],input=c['input'],text=True,timeout=3)==c['expectedOutput']
    put(OA/'translations'/f'{pid}.json',dict(schemaVersion=1,id=pid,packageChecksum=checksum,en=dict(
        title=item['title'],
        description='Given n integer prices, choose two distinct indices per operation. Increase one price by p and decrease the other by p, where p is an integer from 1 to k. Minimize the number of operations to make the maximum minus the minimum strictly less than d.',
        input=f'The first line contains n k d. The second line contains n integer prices. 1 ≤ n ≤ 5, 1 ≤ k ≤ 20, {low} ≤ d ≤ 20. Each initial price is between 1 and 14 inclusive.',
        output='Print the minimum number of operations, or -1 if impossible.',
        explanation='For prices 4 4 14 14 14 the mean is 10. With d=2 all prices must reach 10. Two deficits of 6 and three surpluses of 4 need at least 4 transfers.',
        hints=['Any target interval must contain the mean.','Prune the search by counting unavoidable payments and receipts.'])))
    tpath=OA/'translations'/f'{pid}.json'
    localized=json.loads(tpath.read_text())
    localized['ja']=dict(
        title='価格差を小さくする最小操作回数',
        description='n 個の商品の価格は整数である。毎回異なる二つの商品を選び、一方を p 値上げし、もう一方を p 値下げする。p は 1 以上 k 以下の整数である。最高価格と最低価格の差を d 未満にする最小操作回数を求めよ。',
        input=f'先頭行は n k d、次の行は n 個の整数価格。1 ≤ n ≤ 5、1 ≤ k ≤ 20、{low} ≤ d ≤ 20。初期価格は 1 以上 14 以下。',
        output='最小操作回数を出力する。不可能なら -1 を出力する。',
        explanation='4 4 14 14 14 の平均は 10 で、d=2 なら全価格を 10 に揃える必要がある。各不足額は 6、各余剰額は 4 なので少なくとも 4 回必要である。',
        hints=['最終価格の区間には平均値が含まれる。','必要な受け取り回数と支払い回数を数えて探索を絞り込む。'])
    localized['ko']=dict(
        title='가격 차이를 줄이는 최소 연산 횟수',
        description='정수 가격이 주어진 n 개의 상품에서 매번 서로 다른 두 상품을 고른다. 한 상품의 가격을 p 만큼 올리고 다른 상품은 p 만큼 내린다. p 는 1 이상 k 이하의 정수다. 최댓값과 최솟값의 차이가 d 미만이 되도록 하는 최소 연산 횟수를 구하여라.',
        input=f'첫 줄에 n k d 가 주어지고 둘째 줄에 n 개의 가격이 주어진다. 1 ≤ n ≤ 5, 1 ≤ k ≤ 20, {low} ≤ d ≤ 20. 초기 가격은 1 이상 14 이하의 정수다.',
        output='최소 연산 횟수를 출력한다. 불가능하면 -1 을 출력한다.',
        explanation='4 4 14 14 14 의 평균은 10 이다. d=2 이면 모두 10 이어야 한다. 각각 6 이 부족하고 각각 4 가 남으므로 최소 4 번이 필요하다.',
        hints=['최종 가격의 구간에는 평균이 포함된다.','받고 보내야 하는 횟수의 하한으로 탐색 범위를 줄인다.'])
    localized['vi']=dict(
        title='Số thao tác ít nhất để thu hẹp khoảng giá',
        description='Cho n sản phẩm với giá nguyên. Mỗi thao tác chọn hai sản phẩm khác nhau, tăng giá một sản phẩm thêm p và giảm giá sản phẩm kia đi p, trong đó p là số nguyên từ 1 đến k. Tìm số thao tác ít nhất để hiệu giữa giá cao nhất và thấp nhất nhỏ hơn d.',
        input=f'Dòng đầu chứa n k d. Dòng tiếp theo chứa n giá nguyên. 1 ≤ n ≤ 5, 1 ≤ k ≤ 20, {low} ≤ d ≤ 20. Giá ban đầu từ 1 đến 14.',
        output='In số thao tác ít nhất hoặc -1 nếu không thể thực hiện.',
        explanation='Các giá 4 4 14 14 14 có trung bình bằng 10. Với d=2, mọi giá phải bằng 10. Mỗi khoản thiếu là 6 và mỗi khoản dư là 4 nên cần ít nhất 4 thao tác.',
        hints=['Khoảng giá cuối cùng phải chứa giá trị trung bình.','Đếm số lần nhận và chuyển tối thiểu để cắt bớt nhánh tìm kiếm.'])
    put(tpath,localized)
    val=dict(id=pid,oracleCases=len(oracle),uniqueOracleInputs=len(oracle),referenceStdioCases=len(oracle)+len(cases),
        publicCases=3,hiddenCases=len(cases)-3,exhaustiveDifferentialComparisons=len(small),negativeControls=killed,
        referenceSha256=sha(REF),localValidationOnly=True)
    resolution=dict(id=pid,batch=BATCH,sourceContentHash=item['contentHash'],previousReason=prior['reason'],
        reason='保留原题的整数转移及严格极差条件，使用小规模精确搜索和独立的带编号广度优先枚举核对；无法整除且要求完全相等时约定输出负一。')
    evidence=dict(id=pid,sourceContentHash=item['contentHash'],sourceUrl=item['sourceUrl'],
        sourcePath='web/content/docs/companies/amazon.mdx',gitBlob='70650fad830ad60944ae8036fb4f134d9afc3fab',
        rangeDisclosure='原始规模下最少转账存在组合困难。精确搜索范围为 n≤5，初始价≤14，k,d≤20，保留原下界与全部操作语义。无解输出 -1。')
    if 'sourceEvidence' in prior: evidence['raw']=prior['sourceEvidence']
    return entry,val,resolution,evidence

if __name__=='__main__':
    entries,validation,resolutions,evidence=map(list,zip(*(build(i) for i in (73,289))))
    put(OA/'candidate-batches'/f'{BATCH}.json',dict(schemaVersion=1,items=entries))
    put(OA/'validation'/f'{BATCH}.json',dict(schemaVersion=1,seed=SEED,problems=validation))
    put(OA/'resolutions'/f'{BATCH}.json',dict(schemaVersion=1,items=resolutions))
    put(OA/'source-evidence'/f'{BATCH}.json',dict(schemaVersion=1,sourceCommit=CATALOG['source']['commit'],items=evidence))
