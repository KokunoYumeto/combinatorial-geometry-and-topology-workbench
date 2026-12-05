#!/usr/bin/env python3
# Adapted from the earlier POLISH_TOPOLOGY_PERIODS deliverable, programs/relative_position_dual_rowspaces.py
# Original SHA-256: 1b7bf4aebcdb6b5bf3c6edc0e51e157e65986a77b3bbadee3312b35c1e06f4d1
# Adaptation: GPT-6 Astra (OpenAI), ChatGPT Pro mode, 3 December 2026.
# Mathematical algorithm retained; local imports and invocation names made explicit.
# This is an attributed replay/adaptation of prior code, not a new independent checker.
"""Dual-arrangement counts by rational row spaces and incremental regions.

This deliberately uses no cross products or projective point normalization.
It independently checks the integer-cross-product enumeration and source.
Run: python3 VOL_IV_B_COMBINATORIAL_papers_relative_position_dual_rowspaces.py
"""
from fractions import Fraction as Q
from itertools import combinations
from collections import Counter
import json


def rref(rows):
    a=[list(map(Q,row)) for row in rows]
    r=0
    for c in range(3):
        piv=next((i for i in range(r,len(a)) if a[i][c]),None)
        if piv is None:continue
        a[r],a[piv]=a[piv],a[r]
        d=a[r][c];a[r]=[x/d for x in a[r]]
        for i in range(len(a)):
            if i!=r:
                d=a[i][c];a[i]=[x-d*y for x,y in zip(a[i],a[r])]
        r+=1
        if r==len(a):break
    return tuple(tuple(row) for row in a if any(row))


def kernel_line(a,b):
    rr=rref([a,b]);assert len(rr)==2
    piv=[next(i for i,x in enumerate(row) if x) for row in rr]
    free=next(i for i in range(3) if i not in piv)
    z=[Q(0)]*3;z[free]=Q(1)
    for c,row in zip(piv,rr):z[c]=-row[free]
    return tuple(z)


def audit():
    old=[(1,0,1),(2,0,1),(0,1,1),(0,3,1),(1,1,1),(4,4,1)]
    walls=[kernel_line(a,b) for a,b in combinations(old,2)]
    vertices={rref([a,b]) for a,b in combinations(walls,2)}
    closure={v:tuple(i for i,w in enumerate(walls) if len(rref([*v,w]))==2)
             for v in vertices}
    perline=[sum(i in ids for ids in closure.values()) for i in range(15)]
    # Start with the disk complement of the first projective line. Each
    # subsequent line contributes one new region per distinct old crossing.
    increments=[len({rref([walls[i],walls[j]]) for j in range(i)})
                for i in range(1,15)]
    faces=1+sum(increments)
    out={'method':'Fraction RREF intersection closures and incremental region splitting',
         'vertices':len(vertices),'edges':sum(perline),'faces':faces,
         'intersection_multiplicities':dict(sorted(Counter(map(len,closure.values())).items())),
         'region_increments':increments,'ordinary_positions':len(vertices)-6+sum(perline)+faces}
    assert (out['vertices'],out['edges'],out['faces'],out['ordinary_positions'])==(49,117,69,229)
    out['status']='PASS';return out


if __name__=='__main__':print(json.dumps(audit(),indent=2,sort_keys=True))
