exec(open('and_search.py').read().split('for encoding')[0])
def rotate(x,i):return ((x<<i)|(x>>(6-i)))&63
count=safe=0
for a in range(0,64,2):
 for signs in product([-1,0,1],repeat=5):
    p,q=[sum(2<<i for i,t in enumerate(signs) if t==s) for s in (1,-1)]
    rows=[(rotate(p if i%2 else 0,i),rotate(q if i%2 else a,i)) for i in range(6)]
    count+=1
    if not brute(rows):
        safe+=1
        assert fixed(rows) is not None
assert (count,safe)==(7776,639)
print(count,safe)
