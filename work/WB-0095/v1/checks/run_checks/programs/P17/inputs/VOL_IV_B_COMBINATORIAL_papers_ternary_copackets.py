#!/usr/bin/env python3
"""Independent ternary copacket enumeration, before candidate proof access.

Construct binary copacket-consistent arrays from the definitions, then coarsen
each possible matching of edges. Output contraction profiles, not a formula.
Only Python's standard library and no input files are required.
"""
from itertools import product, combinations
from collections import Counter, defaultdict
import json

def consistent(v, n, edges):
    rows=[[] for _ in range(n)]
    for (i,j),s in zip(edges,v):
        rows[i].append((j,s));rows[j].append((i,s))
    for row in rows:
        a=[s for _,s in sorted(row)]
        if a.count(0)>1:return False
        nz=[s for s in a if s]
        if sum(x!=y for x,y in zip(nz,nz[1:]))>1:return False
        if 0 in a:
            k=a.index(0)
            for sign in (-1,1):
                b=a[:];b[k]=sign
                if sum(x!=y for x,y in zip(b,b[1:]))>1:return False
    return True

def matchings(edges, eligible):
    yield ()
    def rec(start, used, chosen):
        for at in range(start,len(eligible)):
            k=eligible[at];i,j=edges[k]
            if i not in used and j not in used:
                new=chosen+(k,);yield new
                yield from rec(at+1,used|{i,j},new)
    yield from rec(0,set(),())

def enumerate_arrays(n):
    edges=list(combinations(range(n),2));result=set()
    for v in product((-1,1), repeat=len(edges)):
        if not consistent(v,n,edges):continue
        eligible=[]
        for k in range(len(edges)):
            w=list(v);w[k]=0
            if consistent(w,n,edges):eligible.append(k)
        for match in matchings(edges,eligible):
            w=list(v)
            for k in match:w[k]=0
            assert consistent(w,n,edges)
            result.add(tuple(w))
    return edges,result

def main():
    rows=[]
    for n in range(3,7):
        edges,arrays=enumerate_arrays(n);idx={e:k for k,e in enumerate(edges)}
        profiles=defaultdict(Counter);total=Counter()
        for v in arrays:
            j=v.count(0);total[j]+=1
            last=tuple(v[idx[i,n-1]] for i in range(n-1))
            if all(x==-1 for x in last):key='constant_minus'
            elif last[0]==1 and last[-1]==-1 and 0 not in last:
                r=last.index(-1);pivot=v[idx[r-1,r]]
                key=f'cut_{r}_pivot_{pivot}'
            elif 0 in last:
                k=last.index(0)
                if all(x==1 for x in last[:k]) and all(x==-1 for x in last[k+1:]):key=f'zero_{k+1}'
                else:continue
            else:continue
            profiles[key][j]+=1
        rows.append({'n':n,'oriented_contact_counts':dict(sorted(total.items())),
                     'profiles':{k:dict(sorted(v.items())) for k,v in sorted(profiles.items())}})
    assert rows[0]['oriented_contact_counts']=={0:8,1:12}
    assert rows[1]['oriented_contact_counts']=={0:24,1:36,2:6}
    # A row with two contacts, and an interior zero between equal signs, fail.
    e=list(combinations(range(4),2));bad=[1]*6
    bad[e.index((0,1))]=bad[e.index((0,2))]=0
    assert not consistent(bad,4,e)
    bad=[1]*6;bad[e.index((0,2))]=0
    assert not consistent(bad,4,e)
    print(json.dumps({'controls':'passed','rows':rows},indent=2,sort_keys=True))

if __name__=='__main__':main()
