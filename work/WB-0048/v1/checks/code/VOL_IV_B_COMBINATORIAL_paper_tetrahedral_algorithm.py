from itertools import product

def fm(a,b):
    c=0
    while b:
        if b&1: c^=a
        b>>=1; a<<=1
        if a&4: a^=7
    return c
w=(1,2,3)
H=list(product(range(4),range(3)))
def m(p,q):
    a,r=p; b,s=q
    return (a^fm(w[r],b),(r+s)%3)
def iv(p):
    a,r=p
    return (fm(w[-r%3],a),-r%3)
T=[(p,q) for p in H for q in H
   if (p[1],q[1])!=(0,0) and m(p,q)!=m(q,p)]
ix={p:i for i,p in enumerate(T)}
moves=(lambda p,q:(iv(p),q),
       lambda p,q:(iv(q),iv(p)),
       lambda p,q:(q,m(iv(q),iv(p))))
gens=[[ix[f(p,q)] for p,q in T] for f in moves]
def cl(gens):
    n=len(gens[0]); e=tuple(range(n))
    seen={e}; queue=[e]
    for p in queue:
        for g in gens:
            q=tuple(g[i] for i in p)
            if q not in seen:
                seen.add(q); queue.append(q)
    return queue
G=cl(gens)
assert len(T)==96 and len(G)==110592
S=G; factors=[]
for i in (0,1,2,18):
    orbit={g[i] for g in S}
    S=[g for g in S if g[i]==i]
    factors.append(len(orbit))
assert factors==[96,72,4,4] and len(S)==1
