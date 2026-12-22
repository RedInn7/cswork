def solve(raw):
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
