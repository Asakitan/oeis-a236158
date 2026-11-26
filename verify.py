from itertools import product, permutations
from collections import Counter
rows=list(product(range(3),repeat=3))
Q=[1,-3,-19,-24,1,22,11,2,2]
P=[0,69,210,126,-237,-399,-171,-43,-27]
def palettes(a,b):
    def mask(j):return sum(1<<i for i in {a[j],a[j+1],b[j],b[j+1]})
    return mask(0),mask(1)
perms=list(permutations(range(3)))
def perm_mask(m,p):
    return sum(1<<p[i] for i in range(3) if m>>i&1)
def canon(b,l,r):
    return min((tuple(p[i] for i in b),perm_mask(l,p),perm_mask(r,p)) for p in perms)
def certificate():
    start=Counter()
    for a,b in product(rows,repeat=2):
        l,r=palettes(a,b)
        if l!=r:start[canon(b,l,r)]+=1
    edges={}
    for v in start:
        b,l,r=v; edges[v]=Counter()
        for c in rows:
            x,y=palettes(b,c)
            if x!=y and x!=l and y!=r:
                z=canon(c,x,y)
                assert z in start
                edges[v][z]+=1
    D=len(start); seq=[0]; counts=start
    for n in range(1,D+9):
        a,b=divmod(sum(counts.values()),6);assert b==0;seq.append(a)
        nxt=Counter()
        for i,w in counts.items():
            for j,m in edges[i].items():nxt[j]+=w*m
        counts=nxt
    for n in range(len(seq)):
        residual=sum(q*seq[n-j] for j,q in enumerate(Q) if j<=n)
        assert residual==(P[n] if n<len(P) else 0)
    print(f"{D} boundary orbits, {sum(start.values())} initial labeled arrays; coefficients through {len(seq)-1} verified.")
if __name__=='__main__':certificate()
