from itertools import permutations, product, combinations
from functools import lru_cache
T=[[0]*16 for _ in range(16)]
for choices in product(list(combinations((0,1,2,4),2)),repeat=4):
    incoming=[0]*4
    top=0
    for i,dirs in enumerate(choices):
        for d in dirs:
            if d==4:top |= 1<<i
            else:incoming[i^d]+=1
    if all(v in (1,2) for v in incoming):
        bottom=sum((2-v)<<i for i,v in enumerate(incoming))
        T[bottom][top]+=1
M=T
for length in range(2,17):
    M=[[sum(a*b for a,b in zip(row,col)) for col in zip(*T)] for row in M]
    Z=sum(M[i][i] for i in range(16))
    if length==2:assert Z==2970
    if length in (2,3,4,8,16):print('Periodic 2x2xL, L, count, finite root:',length,Z,Z**(1/(8*length)))
@lru_cache(None)
def shapes(n):
    if n==1:return ('.',)
    return tuple((a,b) for k in range(1,n//2+1) for a in shapes(k) for b in shapes(n-k) if k!=n-k or str(a)<=str(b))
def layouts(t,it):
    if t=='.':return [(next(it),)]
    A,B=[layouts(u,it) for u in t]
    return [v for a in A for b in B for v in (a+b,b+a)]
def pairs(t,it,groups):
    if t=='.':return [next(it)]
    a,b=[pairs(u,it,groups) for u in t]
    groups.append([(i,j) for i in a for j in b])
    return a+b
for n in (4,5,6):
    S=shapes(n)
    assert len(S)=={4:2,5:3,6:6}[n]
    best=-1
    for i,L in enumerate(S):
        orders=layouts(L,iter(range(n)))
        pos=[[o.index(j) for j in range(n)] for o in orders[::2]]
        for R in S[i:]:
            for p in permutations(range(n)):
                groups=[]
                pairs(R,iter(p),groups)
                minimum=n*n
                for z in pos:
                    cost=0
                    for g in groups:
                        v=sum(z[a]>z[b] for a,b in g)
                        cost+=min(v,len(g)-v)
                    minimum=min(minimum,cost)
                    if minimum<=best:break
                if minimum>best:
                    best=minimum
                    witness=L,R,p
    print('Exhaustive gamma',n,best,witness)
    L,R,p=witness
    assert min(sum((l.index(a)-l.index(b))*(r.index(a)-r.index(b))<0 for a,b in combinations(range(n),2)) for l in layouts(L,iter(range(n))) for r in layouts(R,iter(p)))==best
def tree(a):
    if len(a)==1:return a[0]
    k=len(a)//2
    return (tree(a[:k]),tree(a[k:]))
def masks(t,n,ms):
    if isinstance(t,int):return [t]
    a,b=[masks(c,n,ms) for c in t]
    ms.append(sum(1<<(min(i,j)*n+max(i,j)) for i in a for j in b))
    return a+b
def score(n,p):
    left=[];right=[]
    masks(tree(list(range(n))),n,left)
    masks(tree(p),n,right)
    inv=sum(1<<(j*n+i) for k,i in enumerate(p) for j in p[k+1:] if j<i)
    pop=lambda x:bin(x).count('1')
    sizes=list(map(pop,right))
    best=n*n
    # Global reflection fixes the left root. Each right flip affects disjoint pairs.
    for k in range(1<<(n-2)):
        if k:inv ^= left[(k&-k).bit_length()-1]
        val=0
        for m,size in zip(right,sizes):
            v=pop(m&inv);val+=min(v,size-v)
            if val>=best:break
        best=min(best,val)
    return best
assert score(4,[0,1,2,3])==0 and score(4,[0,2,1,3])==1
from random import Random
rng=Random(1701)
for n,old,p in [
    (9,11,[7, 2, 1, 4, 6, 0, 5, 8, 3]),
    (10,12,[0, 5, 4, 2, 8, 1, 6, 9, 7, 3]),
    (11,16,[7, 1, 9, 2, 8, 3, 10, 0, 5, 6, 4]),
    (12,18,[8, 10, 0, 4, 2, 7, 3, 9, 6, 1, 5, 11]),
    (13,25,[9, 6, 3, 1, 12, 5, 2, 8, 11, 4, 7, 10, 0]),
    (14,24,[13, 7, 1, 12, 0, 9, 3, 11, 4, 2, 6, 10, 5, 8]),
    (15,36,[11, 0, 8, 10, 3, 13, 6, 7, 2, 9, 5, 4, 12, 14, 1]),
    (16,36,[4, 11, 8, 7, 0, 9, 14, 5, 3, 10, 6, 13, 15, 12, 1, 2]),
]:
    assert score(n,p)==old
    best=old
    for k in range(80 if n<15 else 18):
        t=p.copy()
        i,j=rng.sample(range(n),2)
        t[i],t[j]=t[j],t[i]
        val=score(n,t)
        if val>=best:best,p=val,t
    print('n, previous, new, order',n,old,best,p)
