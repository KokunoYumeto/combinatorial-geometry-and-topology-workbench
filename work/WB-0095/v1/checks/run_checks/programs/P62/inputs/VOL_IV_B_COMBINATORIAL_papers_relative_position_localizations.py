#!/usr/bin/env python3
# Adapted from the earlier POLISH_TOPOLOGY_PERIODS deliverable, programs/relative_position_localizations.py
# Original SHA-256: b19b7410f30757a0cac6cc427445cd340698e46f41e4efa6ce34745843a7497d
# Adaptation: GPT-6 Astra (OpenAI), ChatGPT Pro mode, 3 December 2026.
# Mathematical algorithm retained; local imports and invocation names made explicit.
# This is an attributed replay/adaptation of prior code, not a new independent checker.
"""Exact, independently implemented extension enumeration by rank-two restrictions.

This program does NOT enumerate matching supports or filter ternary vectors by
three-term Pluecker relations. On each old line it lists all possible sign
patterns at old vertices by exact two-dimensional ray arithmetic; it then joins
these finite relations by shared coordinates. The localization theorem says that
the compatible rank-two restrictions are precisely single-element extensions.
The full basis-exchange checker is run separately, without relying on this fact.

Usage: python3 VOL_IV_B_COMBINATORIAL_papers_relative_position_localizations.py --out checks/paper5
Expected distributions: n3 [4,6], n4 [12,18,3], n5 [31,50,15],
n6_convex [74,132,57,4], n6_three_pair [80,150,75,10].
All arithmetic uses Python integers; no numerical angle or tolerance is used.
"""
import argparse
import csv
import hashlib
import json
from collections import Counter
from functools import cmp_to_key
from itertools import combinations
from math import gcd
from pathlib import Path


def sign(x): return (x > 0) - (x < 0)


def cross(a,b):
    return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])


def dot(a,b): return sum(x*y for x,y in zip(a,b))


def primitive(v):
    g=0
    for x in v:g=gcd(g,abs(x))
    assert g
    return tuple(x//g for x in v)


def ray_order(a,b):
    def half(v):return 0 if v[1]>0 or (v[1]==0 and v[0]>=0) else 1
    if half(a)!=half(b):return -1 if half(a)<half(b) else 1
    return -sign(a[0]*b[1]-a[1]*b[0])


def local_patterns(base,i,pairs):
    a=base[i]
    axis=next(e for e in [(1,0,0),(0,1,0),(0,0,1)] if cross(a,e)!=(0,0,0))
    u=cross(a,axis);v=cross(a,u)
    coords={k:(dot(cross(base[l],base[r]),u),dot(cross(base[l],base[r]),v))
            for k,(l,r) in enumerate(pairs) if i in (l,r)}
    rays=set()
    for x,y in coords.values():
        z=primitive((-y,x));rays.add(z);rays.add(tuple(-t for t in z))
    rays=sorted(rays,key=cmp_to_key(ray_order))
    samples=rays+[primitive((a[0]+b[0],a[1]+b[1]))
                  for a,b in zip(rays,rays[1:]+rays[:1])]
    patterns={tuple((k,sign(dot(sample,coords[k]))) for k in sorted(coords)) for sample in samples}
    # For a uniform base, each local restriction has exactly one zero or none.
    assert all(sum(value==0 for _,value in p)<=1 for p in patterns)
    assert len(patterns)==4*(len(base)-1)
    return sorted(patterns)


def enumerate_extensions(base):
    n=len(base);pairs=list(combinations(range(n),2))
    local=[local_patterns(base,i,pairs) for i in range(n)]
    answer=set();nodes=0
    def extend(remaining,assignment):
        nonlocal nodes
        nodes+=1
        if not remaining:
            vector=tuple(assignment[k] for k in range(len(pairs)))
            first=next(x for x in vector if x)
            answer.add(tuple(first*x for x in vector))
            return
        # Fewest compatible local patterns first; ties use the old-line label.
        choices=[]
        for i in remaining:
            compatible=[p for p in local[i] if all(k not in assignment or assignment[k]==x for k,x in p)]
            if not compatible:return
            choices.append((len(compatible),i,compatible))
        _,i,compatible=min(choices,key=lambda z:(z[0],z[1]))
        for p in compatible:
            next_assignment=dict(assignment);next_assignment.update(p)
            extend(tuple(j for j in remaining if j!=i),next_assignment)
    extend(tuple(range(n)),{})
    return pairs,sorted(answer),nodes


CASES={
    'n3':[(1,0,1),(0,1,1),(1,2,1)],
    'n4':[(t,t*t,1) for t in range(4)],
    'n5':[(t,t*t,1) for t in range(5)],
    'n6_convex':[(t,t*t,1) for t in range(6)],
    'n6_three_pair':[(1,0,1),(2,0,1),(0,1,1),(0,3,1),(1,1,1),(4,4,1)],
}
EXPECTED={'n3':[4,6],'n4':[12,18,3],'n5':[31,50,15],
          'n6_convex':[74,132,57,4],'n6_three_pair':[80,150,75,10]}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,default=Path('checks/paper5'))
    args=parser.parse_args();out=args.out;out.mkdir(parents=True,exist_ok=True)
    summaries=[]
    for name,base in CASES.items():
        triples=list(combinations(range(len(base)),3))
        determinants=[dot(base[i],cross(base[j],base[k])) for i,j,k in triples]
        assert all(determinants)
        pairs,positions,nodes=enumerate_extensions(base)
        n=len(base);dist=Counter(p.count(0) for p in positions)
        counts=[dist[k] for k in range(n//2+1)]
        assert counts==EXPECTED[name],(name,counts)
        # Independent exact checks of the two identities and the genus formula.
        fminus=sum((-1)**k*c for k,c in enumerate(counts))
        derivative_minus=sum(k*((-1)**(k-1))*c for k,c in enumerate(counts) if k)
        assert fminus==1-n
        assert derivative_minus==n*(n-1)
        b=n*(n-1);fprime=sum(k*c for k,c in enumerate(counts));faces=sum(counts)
        edges=2*fprime+2*b;vertices=edges//2
        crosscaps=2-(vertices-edges+faces)
        assert crosscaps==n+1+sum(2*(k-1)*c for k,c in enumerate(counts) if k%2)
        raw=''.join(' '.join(map(str,p))+'\n' for p in positions)
        (out/f'counts_{name}_positions.txt').write_text(raw)
        # Input schema consumed by the historical independent checkers.
        input_data={'case':name,'n':n,'base_vectors':base,'pairs':pairs,
                    'base_chirotope':[[*t,sign(d)] for t,d in zip(triples,determinants)],
                    'generation_method':'rank-two localization relation join'}
        (out/f'counts_{name}_input.json').write_text(json.dumps(input_data,indent=2)+'\n')
        summary={'case':name,'counts':counts,'vertices':vertices,'edges':edges,'faces':faces,
                 'crosscaps':crosscaps,'F_minus_one':fminus,'Fprime_minus_one':derivative_minus,
                 'search_nodes':nodes,'positions_sha256':hashlib.sha256(raw.encode()).hexdigest()}
        summaries.append(summary);print(json.dumps(summary),flush=True)
    (out/'localization_summary.json').write_text(json.dumps(summaries,indent=2)+'\n')


if __name__=='__main__':main()
