from itertools import combinations,product
# Rows are (positive mask, negative mask). First search rotation-symmetric networks.
def fixed(rows):
    for x in range(1<<len(rows)):
        if all(bool(x>>i&1)==(x&p==p and not x&q) for i,(p,q) in enumerate(rows)):return x
    return None
def negative(rows):
    # For arc j->i all OTHER inputs of i must be satisfied simultaneously.
    outgoing=[[] for _ in rows]
    for i,(p,q) in enumerate(rows):
        for j in range(len(rows)):
            b=1<<j
            if (p|q)&b:outgoing[j].append((i,p&~b,q&~b,bool(q&b)))
    def visit(j,seen,P,N,odd):
        for i,p,q,neg in outgoing[j]:
            if i<root or p&N or q&P:continue
            if i==root:
                if odd!=neg:return True
            elif not seen>>i&1 and visit(i,seen|1<<i,P|p,N|q,odd!=neg):return True
        return False
    for root in range(len(rows)):
        if visit(root,1<<root,0,0,False):return True
    return False
def brute(rows):
    n=len(rows)
    def f(i,x):
        p,q=rows[i]
        return int(x&p==p and not x&q)
    for x in range(1<<n):
        reach=[1<<i for i in range(2*n)]
        for j in range(n):
            for i in range(n):
                sign=f(i,x|1<<j)-f(i,x&~(1<<j))
                if sign:
                    for side in range(2):reach[2*j+side]|=1<<(2*i+(side^(sign<0)))
        for k in range(2*n):
            for j in range(2*n):
                if reach[j]>>k&1:reach[j]|=reach[k]
        if any(reach[i]>>(i+1)&1 for i in range(0,2*n,2)):return True
    return False
for encoding in product((-1,0,1),repeat=4):
    rows=[tuple(sum(1<<j for j in range(2) if encoding[2*i+j]==s) for s in (1,-1)) for i in range(2)]
    assert negative(rows)==brute(rows)
print('Independent local-cycle checks passed for all 81 two-variable networks')
for n in range(6,12):
    total=0
    for size in (1,2,3,4):
        for offsets in combinations(range(1,n),size):
            for signs in product((0,1),repeat=size):
                if not any(signs):continue
                rows=[tuple(sum(1<<((i+j)%n) for j,t in zip(offsets,signs) if t==s) for s in (0,1)) for i in range(n)]
                total+=1
                if negative(rows) or fixed(rows)!=None:continue
                assert not brute(rows)
                print('CANDIDATE',n,rows)
                raise SystemExit
    print('n',n,'rotation-symmetric patterns tested',total,'no candidate in subset')
