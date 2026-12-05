#!/usr/bin/env python3
"""Relative-position contact certificates.

Original exact-arithmetic implementation by GPT-6 Astra Pro, 2 December 2026.
A separate reasoning-effort setting was not exposed. No supplied or external
checking code is imported. Core determinant, constraint-search, and exchange
routines are the author's own preparatory implementation, now self-contained.
All inputs are explicit integer vectors or combinatorial definitions.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import factorial
from pathlib import Path
import argparse
import hashlib
import json


def row_options(chi, n, i):
    """All nonloop direction rows of M/i, including parallel old classes.

    At direction j the zero class is {k:chi(i,k,j)=0}. Its two resolutions
    are fixed by parallelism signs relative to any l outside that class.
    No all-zero row is allowed: that would make d parallel to old i.
    """
    rows = set()
    for j in range(n):
        if j == i:
            continue
        parallel = [k for k in range(n) if k != i and chi[i,k,j] == 0]
        l = next(k for k in range(n) if chi[i,j,k])
        for orientation in (-1, 1):
            for resolution in (-1, 0, 1):
                row = [orientation*chi[i,k,j] for k in range(n)]
                for k in parallel:
                    row[k] = resolution*chi[i,k,l]*chi[i,j,l]
                rows.add(tuple(row))
    return sorted(rows)

def sign(x):
    return (x > 0) - (x < 0)

def determinant(a, b, c):
    return (a[0]*(b[1]*c[2]-b[2]*c[1])
            - a[1]*(b[0]*c[2]-b[2]*c[0])
            + a[2]*(b[0]*c[1]-b[1]*c[0]))

def alternating_table(points):
    n = len(points)
    return {(i, j, k): sign(determinant(points[i], points[j], points[k]))
            for i in range(n) for j in range(n) for k in range(n)}

def enumerate_extensions(chi, n):
    options = {i: row_options(chi, n, i) for i in range(n)}
    chosen = {}
    answer = []

    def visit(remaining):
        if not remaining:
            upper = tuple(chosen[a][b] for a, b in combinations(range(n), 2))
            if next(x for x in upper if x) == 1:
                answer.append(tuple(chosen[i] for i in range(n)))
            return
        i = min(remaining, key=lambda j: len(remaining[j]))
        for row in remaining[i]:
            reduced = {}
            for j, rows in remaining.items():
                if j == i:
                    continue
                allowed = [r for r in rows if r[i] == -row[j]]
                if not allowed:
                    break
                reduced[j] = allowed
            else:
                chosen[i] = row
                visit(reduced)
                del chosen[i]
    visit(options)
    return answer

def extended_chi(chi, q):
    n = len(q)
    def value(i, j, k):
        if len({i, j, k}) < 3:
            return 0
        if n not in (i, j, k):
            return chi[i, j, k]
        if k == n:
            return q[i][j]
        if i == n:
            return q[j][k]
        return -q[i][k]
    return value

def signed_exchange_check(chi, q):
    f = extended_chi(chi, q)
    bases = [b for b in combinations(range(len(q)+1), 3) if f(*b)]
    count = 0
    for x in bases:
        for distinguished in range(3):
            x0 = x[distinguished]
            x1, x2 = [x[j] for j in range(3) if j != distinguished]
            cx = f(x0, x1, x2)
            for y in bases:
                rhs = cx*f(*y)
                ok = False
                for j in range(3):
                    replaced = list(y)
                    replaced[j] = x0
                    if f(y[j], x1, x2)*f(*replaced) == rhs:
                        ok = True
                        break
                assert ok, (q, x, distinguished, y)
                count += 1
    return count

def perfect_matchings(labels):
    if not labels:
        yield ()
        return
    i = labels[0]
    for p in range(1, len(labels)):
        j = labels[p]
        for rest in perfect_matchings(labels[1:p]+labels[p+1:]):
            yield ((i, j),)+rest

def matching_certificate(chi, n, matching):
    mate = {}
    for i, j in matching:
        mate[i], mate[j] = j, i
    edge = {(i, j): chi[i, j, mate[i]]*chi[i, j, mate[j]]
            for i in range(n) for j in range(n)
            if i != j and mate[i] != j}
    eps = {0: 1}
    stack = [0]
    while stack:
        i = stack.pop()
        for j in range(n):
            if (i, j) not in edge:
                continue
            needed = eps[i]*edge[i, j]
            if j in eps:
                if eps[j] != needed:
                    return None
            else:
                eps[j] = needed
                stack.append(j)
    assert len(eps) == n
    q = tuple(tuple(0 if i == j or mate[i] == j
                    else eps[i]*chi[i, j, mate[i]] for j in range(n))
              for i in range(n))
    assert all(q[i][j] == -q[j][i] for i in range(n) for j in range(n))
    return q


def old_vertices(chi, n):
    return sorted({tuple(k for k in range(n) if chi[i,j,k] == 0)
                   for i,j in combinations(range(n),2)})


def contact_supports(q, vertices):
    return tuple(v for v in vertices if q[v[0]][v[1]] == 0)


def coefficient(n, j):
    if j < 0 or 2*j > n:
        return 0
    v = (Fraction(n*factorial(n-j-2)*(n*n+3*n-6*j-4),
                  factorial(j)*factorial(n-2*j))*Fraction(2)**(n-2*j-3))
    if j == 0:
        v -= n
    assert v.denominator == 1
    return int(v)


def row_valid(row):
    def no_two_changes(word):
        return sum(a != b for a,b in zip(word,word[1:])) <= 1
    if row.count(0) > 1:
        return False
    if 0 not in row:
        return no_two_changes(row)
    k = row.index(0)
    return all(no_two_changes(row[:k]+[s]+row[k+1:]) for s in (-1,1))


def check_boundary(chi, ext):
    n = len(ext[0])
    vertices = old_vertices(chi,n)
    contacts = [contact_supports(q,vertices) for q in ext]
    counts = Counter(len(c) for c in contacts)
    b = sum(map(len,vertices))
    assert sum((-1)**j*c for j,c in counts.items()) == 1-n
    assert sum(j*(-1)**(j-1)*c for j,c in counts.items() if j) == b
    for v in vertices:
        assert sum((-1)**(len(c)-1) for c in contacts if v in c) == len(v)
    fp = sum(j*c for j,c in counts.items())
    chi_surface = len(ext)-fp-b
    h = n+1+4*sum(((j-1)//2)*c for j,c in counts.items() if j>=3 and j%2)
    assert h == 2-chi_surface
    return {'c':[counts[j] for j in range(max(counts)+1)],
            'old_vertex_supports':[[x+1 for x in v] for v in vertices],
            'b':b, 'predicted_surface_f':[fp+b,2*(fp+b),len(ext)],
            'predicted_surface_crosscaps':h}


def oriented_stable_graphs(ext):
    n = len(ext[0]); pairs=list(combinations(range(n),2)); out=set()
    for q in ext:
        if any(q[i][j] == 0 for i,j in pairs):
            continue
        bits=sum(1<<k for k,(i,j) in enumerate(pairs) if q[i][j]<0)
        out.add(bits);out.add(((1<<len(pairs))-1)^bits)
    return sorted(out)


def boolean_intervals(graphs):
    """Direct interval cardinalities in the inclusion poset, not matching tests."""
    count=Counter()
    for g in graphs:
        for h in graphs:
            if g & ~h:
                continue
            j=(h^g).bit_count()
            if (1<<j)>len(graphs):
                continue
            size=sum(not(g & ~k) and not(k & ~h) for k in graphs)
            if size == 1<<j:
                count[j]+=1
    return count


def matching_record(chi,n,matching):
    q=matching_certificate(chi,n,matching)
    mate={a:b for i,j in matching for a,b in ((i,j),(j,i))}
    if q is not None:
        eps=[]
        for i in range(n):
            j=next(j for j in range(n) if j not in (i,mate[i]))
            eps.append(q[i][j]*chi[i,j,mate[i]])
        return {'pairs':[[i+1,j+1] for i,j in matching], 'epsilon':eps}
    for i,j,k in combinations(range(n),3):
        if len({min(v,mate[v]) for v in (i,j,k)})<3:
            continue
        def a(u,v):
            return chi[u,v,mate[u]]*chi[u,v,mate[v]]
        if a(i,j)*a(j,k)*a(k,i)<0:
            return {'pairs':[[i+1,j+1] for i,j in matching],
                    'negative_triangle':[i+1,j+1,k+1]}
    raise AssertionError('No triangle obstruction for rejected multipartite case')


def expected_cyclic_matchings(n):
    def matching_of(f):
        return tuple(sorted({tuple(sorted((i,f(i)))) for i in range(n)}))
    return {matching_of(lambda i:(i+n//2)%n)} | {
        matching_of(lambda i,r=r:(2*r+1-i)%n) for r in range(n//2)}


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--max-n',type=int,default=10)
    ap.add_argument('--matching-max',type=int,default=14)
    ap.add_argument('--exchange-max',type=int,default=6)
    ap.add_argument('--output',type=Path)
    args=ap.parse_args()
    assert 3<=args.max_n<=12 and 4<=args.matching_max<=16
    out={'model':'GPT-6 Astra Pro','date':'2026-12-02',
         'reasoning_setting':'not exposed',
         'arithmetic':'exact integers and fractions; no floating point',
         'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
         'surface_scope':'counts predicted from proved formulas; this program does not construct side gluings',
         'alternating':{},'other_arrangements':{},'saturated':{}}
    out['negative_controls']={}
    assert not row_valid([0,1,-1])
    assert not row_valid([1,0,1])
    assert row_valid([0,1,1]) and row_valid([1,0,-1])
    out['negative_controls']['endpoint_zero_then_sign_change']='rejected'
    out['negative_controls']['zero_between_equal_signs']='rejected'
    for n in range(3,args.max_n+1):
        pts=[(t,t*t,1) for t in range(n)];chi=alternating_table(pts)
        ext=enumerate_extensions(chi,n)
        rec=check_boundary(chi,ext)
        formula=[coefficient(n,j) for j in range(n//2+1)]
        assert rec['c']==formula
        free=Counter(sum(q[i][j]==0 for i,j in combinations(range(n),2))
                     for q in ext if all(q[i][n-1] for i in range(n-1)))
        assert all(n*free[j]==(n-2*j)*formula[j] for j in range(n//2+1))
        rec['contact_free_last_line']=[free[j] for j in range(n//2+1)]
        rec['signed_exchange_checks']=0
        if n<=args.exchange_max:
            rec['signed_exchange_checks']=sum(signed_exchange_check(chi,q) for q in ext)
        if n<=6:
            bi=boolean_intervals(oriented_stable_graphs(ext))
            rec['direct_boolean_intervals']={str(k):v for k,v in sorted(bi.items())}
            if n>=4:
                assert bi==Counter({j:2*formula[j] for j in range(n//2+1)})
            else:
                assert bi[3]==1 and coefficient(3,3)==0
                out['negative_controls']['n3_boolean_formula_exclusion']='detected rank-three interval'
        out['alternating'][str(n)]=rec
        print('alternating',n,formula,flush=True)
    fixtures={
        'B6':[(1,0,1),(2,0,1),(0,1,1),(0,3,1),(1,1,1),(4,4,1)],
        'three_concurrent_plus_transversal':[(1,0,0),(0,1,0),(1,1,0),(0,0,1)],
        'two_triple_vertices':[(1,0,0),(0,1,0),(1,1,0),(0,0,1),(1,0,1)],
        'three_triple_vertices':[(1,0,0),(0,1,0),(1,1,0),(0,0,1),(1,0,1),(0,1,1)]}
    for name,pts in fixtures.items():
        n=len(pts);chi=alternating_table(pts);ext=enumerate_extensions(chi,n)
        rec=check_boundary(chi,ext)
        rec['input_vectors']=pts
        rec['increasing_triple_determinants']=[determinant(pts[i],pts[j],pts[k])
                                               for i,j,k in combinations(range(n),3)]
        rec['signed_exchange_checks']=sum(signed_exchange_check(chi,q) for q in ext)
        out['other_arrangements'][name]=rec
        print(name,rec['c'],flush=True)
    assert out['other_arrangements']['B6']['c']==[80,150,75,10]
    assert out['other_arrangements']['three_concurrent_plus_transversal']['c']==[6,9]
    for n in range(4,args.matching_max+1,2):
        chi=alternating_table([(t,t*t,1) for t in range(n)])
        accepted=set();tested=0
        for matching in perfect_matchings(list(range(n))):
            tested+=1
            if matching_certificate(chi,n,matching) is not None:
                accepted.add(tuple(sorted(matching)))
        assert accepted==expected_cyclic_matchings(n)
        assert len(accepted)==n//2+1
        out['saturated'][str(n)]={'matchings_tested':tested,
            'accepted_count':len(accepted),
            'accepted':[[[i+1,j+1] for i,j in mat] for mat in sorted(accepted)]}
        print('saturated',n,tested,len(accepted),flush=True)
    out['six_line_certificates']={}
    for name,pts in [('A6',[(t,t*t,1) for t in range(6)]),('B6',fixtures['B6'])]:
        chi=alternating_table(pts)
        out['six_line_certificates'][name]=[matching_record(chi,6,mat)
                              for mat in perfect_matchings(list(range(6)))]
    bad=matching_certificate(alternating_table([(t,t*t,1) for t in range(6)]),
                             6,((0,1),(2,3),(4,5)))
    assert bad is None
    out['negative_controls']['alternating_12_34_56']='rejected by triangle 135'
    chi=alternating_table([(t,t*t,1) for t in range(7)])
    q=[[0,0,1,1,1,1,1],[0,0,1,1,1,1,1],[-1,-1,0,1,1,-1,-1],
       [-1,-1,-1,0,0,-1,-1],[-1,-1,-1,0,0,-1,-1],
       [-1,-1,1,1,1,0,-1],[-1,-1,1,1,1,1,0]]
    r=[row[:] for row in q];u=[row[:] for row in q]
    r[2][5],r[5][2],r[2][6],r[6][2]=1,-1,0,0
    u[2][5],u[5][2]=0,0
    out['contact_support_counterexample']={}
    for name,v in [('q',q),('r',r),('u',u)]:
        tests=signed_exchange_check(chi,v)
        zeros=[[i+1,j+1] for i,j in combinations(range(7),2) if v[i][j]==0]
        out['contact_support_counterexample'][name]={'contacts':zeros,'exchange_checks':tests}
    assert all(u[i][j]==0 or u[i][j]==q[i][j] for i,j in combinations(range(7),2))
    assert q[0][2]==r[0][2]==1 and q[2][5]==-r[2][5]==-1
    out['negative_controls']['support_inclusion_not_specialization']='nonzero sign reversal detected'
    text=json.dumps(out,indent=2)+'\n'
    if args.output:
        args.output.write_text(text)
        print('wrote',args.output,flush=True)
    else:
        print(text)


if __name__=='__main__':
    main()
