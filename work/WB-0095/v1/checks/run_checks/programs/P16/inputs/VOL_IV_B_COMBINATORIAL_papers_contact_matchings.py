#!/usr/bin/env python3
"""Alternating-chirotope signed-graph test, independent of candidate proofs."""
from itertools import combinations
import json

def chi(i,j,k):
    if len({i,j,k})<3:return 0
    a=(i,j,k)
    return (-1)**sum(a[x]>a[y] for x in range(3) for y in range(x+1,3))

def pairings(labels):
    if not labels:
        yield ();return
    i=labels[0]
    for k,j in enumerate(labels[1:],1):
        for rest in pairings(labels[1:k]+labels[k+1:]):yield ((i,j),)+rest

def admissible(pairs,n):
    partner={i:j for a,b in pairs for i,j in [(a,b),(b,a)]}
    signs={0:1};queue=[0]
    while queue:
        i=queue.pop()
        for j in range(n):
            if j==i or j==partner[i]:continue
            edge=chi(i,j,partner[i])*chi(i,j,partner[j])
            predicted=signs[i]*edge
            if j in signs:
                if signs[j]!=predicted:return False
            else:signs[j]=predicted;queue.append(j)
    assert len(signs)==n
    return True

def main():
    rows=[]
    for n in range(4,15,2):
        good={tuple(sorted(p)) for p in pairings(tuple(range(n))) if admissible(p,n)}
        m=n//2
        expected={tuple((i,i+m) for i in range(m))}
        for r in range(m):
            expected.add(tuple(sorted((i,(2*r+1-i)%n) for i in range(n) if i<(2*r+1-i)%n)))
        assert good==expected
        rows.append({'n':n,'admissible_count':len(good),'admissible_matchings':sorted(good)})
    assert not admissible(((0,1),(2,3),(4,5)),6)
    assert admissible(((0,3),(1,4),(2,5)),6)
    assert rows[0]['admissible_count']==3
    print(json.dumps({'positive_and_false_controls':'passed','rows':rows},indent=2,sort_keys=True))

if __name__=='__main__':main()
