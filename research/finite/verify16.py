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
p=[4,10,1,12,2,8,7,14,3,9,5,13,0,15,11,6]
assert sorted(p)==list(range(16))
v=score(16,p)
assert v==48
print(v)
