#!/usr/bin/env python3
# Adapted from the earlier POLISH_TOPOLOGY_PERIODS deliverable, programs/relative_position_polygon_obstruction.py
# Original SHA-256: a412856eb4cededfe21aa88b4a8ba6f87e43d895704c4b3322edbfc3e318f914
# Adaptation: GPT-6 Astra (OpenAI), ChatGPT Pro mode, 3 December 2026.
# Mathematical algorithm retained; local imports and invocation names made explicit.
# This is an attributed replay/adaptation of prior code, not a new independent checker.
"""Find a false stable polygon by word order, not extension enumeration.

Run: python3 VOL_IV_B_COMBINATORIAL_papers_relative_position_polygon_obstruction.py
Enumerates all 3,840 signed half-words starting with +1. It independently
computes local empty-triangle tests and all rank-three sign GP relations.
"""
from itertools import combinations, permutations, product
import json

OLD = tuple((t,t*t,1) for t in range(6))


def det(a,b,c):
    return (a[0]*(b[1]*c[2]-b[2]*c[1])
            -a[1]*(b[0]*c[2]-b[2]*c[0])
            +a[2]*(b[0]*c[1]-b[1]*c[0]))


def sign(x):
    return (x>0)-(x<0)


def q_of_word(w):
    pos={a:i for i,a in enumerate(w)}
    return {(i,j): (0 if i==j else
                    1 if 0<(pos[j]-pos[i])%12<(pos[-i]-pos[i])%12 else -1)
            for i in range(1,7) for j in range(1,7)}


def chi_old(i,j,k):
    return sign(det(OLD[i-1],OLD[j-1],OLD[k-1]))


def chi(i,j,k,q):
    x=(i,j,k)
    if len(set(x))<3:
        return 0
    if 7 not in x:
        return chi_old(i,j,k)
    p=x.index(7)
    rem=[v for v in x if v!=7]
    return (-1 if p==1 else 1)*q[tuple(rem)]


def triangles(w,q):
    out=[]
    for t in range(12):
        a,b=w[t],w[(t+1)%12]
        i,j=abs(a),abs(b)
        eps,eta=sign(a),sign(b)
        if all(len({chi_old(i,j,k)*q[i,j],eps*q[i,k],eta*q[j,k]})==1
               for k in range(1,7) if k not in (i,j)):
            out.append({'index':t,'labels':[a,b]})
    return out


def bad_relation(q):
    for lam in range(1,8):
        for a,b,c,e in combinations([i for i in range(1,8) if i!=lam],4):
            p=(chi(lam,a,b,q)*chi(lam,c,e,q),
               -chi(lam,a,c,q)*chi(lam,b,e,q),
               chi(lam,a,e,q)*chi(lam,b,c,q))
            if p in ((1,1,1),(-1,-1,-1)):
                return {'labels':[lam,a,b,c,e],'products':p}
    return None


def audit():
    assert all(chi_old(*t) for t in combinations(range(1,7),3))
    checked=0
    witnesses=[]
    valid=0
    for order in permutations(range(2,7)):
        for signs in product((1,-1),repeat=5):
            half=(1,)+tuple(s*i for s,i in zip(signs,order))
            w=half+tuple(-x for x in half)
            checked+=1
            q=q_of_word(w)
            ts=triangles(w,q)
            rel=bad_relation(q)
            valid += rel is None
            if len(ts)<3:
                continue
            if rel:
                witnesses.append({'word':w,'triangle_candidates':ts,
                                  'failed_gp_relation':rel})
    assert checked==3840 and witnesses
    return {'method':'complete signed half-word search with independent determinant and GP tests',
            'old_line_vectors':OLD,'half_words_checked':checked,
            'valid_oriented_stable_words':valid,
            'false_words_with_at_least_three_candidates':len(witnesses),
            'first_witness':witnesses[0],'status':'PASS'}


if __name__=='__main__':
    print(json.dumps(audit(),indent=2,sort_keys=True))
