#!/usr/bin/env python3
"""Independent definitions-based exact reconstruction, 2 December 2026.

No third-party packages, downloaded tables, or pre-existing proof/program input.
All inputs below are the matrices/parameters in MAIN_STATEMENTS_ONLY.md.
Output is deterministic. Assertions are proof obligations, not optimizations.
"""
from collections import deque
from itertools import combinations, product
from pathlib import Path
import hashlib
import json


def egcd(a, b):
    oldr, r, olds, s, oldt, t = a, b, 1, 0, 0, 1
    while r:
        q = oldr // r
        oldr, r, olds, s, oldt, t = r, oldr-q*r, s, olds-q*s, t, oldt-q*t
    if oldr < 0:
        return -oldr, -olds, -oldt
    return oldr, olds, oldt


class Ring:
    """Z, Z/n, or Z[t]/(t^2+t-1) and its quotient modulo n.

    Elements use the integral basis (1,t); the second coordinate is zero
    in the rational-integer case. Equality is exact, with no floating point.
    """
    def __init__(self, golden=False, modulus=0):
        self.golden, self.modulus = golden, modulus
        self.zero, self.one = (0, 0), (1, 0)

    def element(self, a, b=0):
        if isinstance(a, tuple):
            a, b = a
        assert self.golden or b == 0
        if self.modulus:
            a, b = a % self.modulus, b % self.modulus
        return (a, b)

    def add(self, x, y):
        return self.element(x[0]+y[0], x[1]+y[1])

    def neg(self, x):
        return self.element(-x[0], -x[1])

    def mul(self, x, y):
        a, b = x
        c, d = y
        return self.element(a*c+b*d, a*d+b*c-b*d)

    def inverse_unit(self, x):
        a, b = x
        norm = a*a-a*b-b*b
        if self.modulus:
            g, s, _ = egcd(norm, self.modulus)
            if g != 1:
                return None
            return self.element(s*(a-b), -s*b)
        if abs(norm) != 1:
            return None
        return self.element(norm*(a-b), -norm*b)

    def bezout_one(self, residuals):
        """Return c with sum c_i residuals_i=1, or None.

        For O, use the lattice spanned by r_i and t*r_i in Z^2.
        The gcd of its 2x2 minors is one exactly when this ideal is O.
        D e_1 = d*u-b*v for u=(a,b), v=(c,d) reconstructs coefficients.
        """
        n = len(residuals)
        for i, r in enumerate(residuals):
            inv = self.inverse_unit(r)
            if inv is not None:
                ans = [self.zero] * n
                ans[i] = inv
                return ans
        if self.modulus:
            # The only modular instances used by incidence enumeration are fields.
            return None
        if not self.golden:
            g, coeff = 0, [0]*n
            for i, r in enumerate(residuals):
                ng, u, v = egcd(g, r[0])
                coeff = [u*c for c in coeff]
                coeff[i] += v
                g = ng
            return [self.element(c) for c in coeff] if g == 1 else None
        cols = []
        for a, b in residuals:
            cols.extend(((a, b), (b, a-b)))
        g, coeff = 0, [0]*len(cols)
        for i, j in combinations(range(len(cols)), 2):
            a, b = cols[i]
            c, d = cols[j]
            det = a*d-b*c
            ng, u, v = egcd(g, det)
            coeff = [u*c0 for c0 in coeff]
            coeff[i] += v*d
            coeff[j] -= v*b
            g = ng
            if g == 1:
                ans = [self.element(coeff[2*k], coeff[2*k+1]) for k in range(n)]
                assert self.sum(self.mul(x, y) for x, y in zip(ans, residuals)) == self.one
                return ans
        return None

    def sum(self, seq):
        ans = self.zero
        for x in seq:
            ans = self.add(ans, x)
        return ans


def identity(R):
    return tuple(R.one if i == j else R.zero for i in range(4) for j in range(4))


def mm(A, B, R):
    return tuple(R.sum(R.mul(A[4*i+k], B[4*k+j])
                       for k in range(4) if A[4*i+k] != R.zero and B[4*k+j] != R.zero)
                 for i in range(4) for j in range(4))


def generators(R, a, b):
    o, z, m = R.one, R.zero, R.element(-1)
    c = R.add(o, b)
    s0 = (m,a,a,o, z,o,z,z, z,z,o,z, z,z,z,o)
    s1 = (z,o,R.neg(c),z, o,z,c,z, z,z,o,z, z,z,z,o)
    s2 = (o,z,z,z, z,z,o,z, z,o,z,z, z,z,z,o)
    return s0, s1, s2


def generated_group(gens, R, cap=10000):
    I = identity(R)
    assert all(mm(s,s,R) == I for s in gens)
    G, index, words = [I], {I: 0}, [()]
    for g in G:
        w = words[index[g]]
        for i, s in enumerate(gens):
            h = mm(g,s,R)
            if h not in index:
                index[h] = len(G)
                G.append(h)
                words.append(w+(i,))
                assert len(G) <= cap, 'finite-group search exceeded declared guard'
    inv = []
    for g, w in zip(G, words):
        h = I
        for i in reversed(w):
            h = mm(h, gens[i], R)
        assert mm(g,h,R) == I and mm(h,g,R) == I
        inv.append(h)
    return G, index, words, inv


def right_cosets(G, index, H, R):
    """Return representatives and a map g -> index of gH (left cosets)."""
    reps, which = [], {}
    for g in G:
        if index[g] in which:
            continue
        k = len(reps)
        reps.append(g)
        members = {index[mm(g,h,R)] for h in H}
        assert len(members) == len(H)
        assert not members.intersection(which)
        for j in members:
            which[j] = k
    assert len(which) == len(G)
    return reps, which


def components(adj):
    unseen, sizes = set(adj), []
    while unseen:
        todo, seen = [next(iter(unseen))], set()
        while todo:
            x = todo.pop()
            if x in seen:
                continue
            seen.add(x)
            todo.extend(adj[x]-seen)
        unseen -= seen
        sizes.append(len(seen))
    return sorted(sizes)


CERTIFICATES = []
WITNESSES = {}


def certify_nonzero(R, residuals, label, record=True):
    c = R.bezout_one(residuals)
    assert c is not None, ('non-unimodular residual', label, residuals)
    assert R.sum(R.mul(x,y) for x,y in zip(c,residuals)) == R.one
    if record:
        CERTIFICATES.append({'label': label, 'r': residuals, 'c': c})


def configuration(name, R, a, b, record=True):
    gens = generators(R, a, b)
    G, gi, words, inv = generated_group(gens, R)
    z = R.zero
    Hv = [g for g in G if all(g[i] == z for i in (3,7,11))]
    He = [g for g in G if all(g[i] == z for i in (4,7,8,11))]
    Hf = [g for g in G if all(g[i] == z for i in (8,9,11))]
    V, vi = right_cosets(G,gi,Hv,R)
    E, ei = right_cosets(G,gi,He,R)
    F, fi = right_cosets(G,gi,Hf,R)
    points = [tuple(g[i] for i in (3,7,11)) for g in V]
    assert len(set(points)) == len(points)
    frame = [((0,0),(0,0),(0,0)), ((1,0),(0,0),(0,0)),
             ((0,0),(1,0),(0,0)), ((0,0),(0,0),(1,0))]
    assert all(p in points for p in frame)
    before = len(CERTIFICATES)
    for i,j in combinations(range(len(V)),2):
        residual = [R.add(x,R.neg(y)) for x,y in zip(points[i],points[j])]
        certify_nonzero(R,residual,[name,'V!=V',i,j],record)
    ve, vf, ef = set(), set(), set()
    for i,p in enumerate(V):
        for j,e in enumerate(E):
            rel = mm(inv[gi[e]],p,R)
            r = [rel[7],rel[11]]
            if all(x == z for x in r):
                ve.add((i,j))
            else:
                certify_nonzero(R,r,[name,'V!<E',i,j],record)
        for k,f in enumerate(F):
            rel = mm(inv[gi[f]],p,R)
            r = [rel[11]]
            if r[0] == z:
                vf.add((i,k))
            else:
                certify_nonzero(R,r,[name,'V!<F',i,k],record)
    for j,e in enumerate(E):
        for k,f in enumerate(F):
            rel = mm(inv[gi[f]],e,R)
            r = [rel[8],rel[11]]
            if all(x == z for x in r):
                ef.add((j,k))
            else:
                certify_nonzero(R,r,[name,'E!<F',j,k],record)
    endpoints = [frozenset(i for i in range(len(V)) if (i,j) in ve) for j in range(len(E))]
    facepoints = [frozenset(i for i in range(len(V)) if (i,k) in vf) for k in range(len(F))]
    assert all(len(x) == 2 for x in endpoints)
    assert len(set(endpoints)) == len(E)
    assert len(set(facepoints)) == len(F)
    assert all(sum((j,k) in ef for k in range(len(F))) == 2 for j in range(len(E)))
    for i,k in vf:
        assert sum((i,j) in ve and (j,k) in ef for j in range(len(E))) == 2
    flags = {(i,j,k) for i,j in ve for k in range(len(F)) if (j,k) in ef}
    assert all((i,k) in vf for i,j,k in flags)
    assert all(any(jj == j for _,jj,_ in flags) for j in range(len(E)))
    assert all(any(ii == i and kk == k for ii,_,kk in flags) for i,k in vf)
    assert all(any(kk == k for _,_,kk in flags) for k in range(len(F)))
    orbit_flags = {(vi[j],ei[j],fi[j]) for j in range(len(G))}
    assert len(flags) == len(G) and flags == orbit_flags
    base = (vi[0],ei[0],fi[0])
    for rank,s in enumerate(gens):
        j = gi[s]
        moved = (vi[j],ei[j],fi[j])
        assert [i for i in range(3) if base[i] != moved[i]] == [rank]
    vres, fres = [], []
    for i in range(len(V)):
        adj = {('e',j): set() for j in range(len(E)) if (i,j) in ve}
        adj.update({('f',k): set() for k in range(len(F)) if (i,k) in vf})
        for _,j,k in (fl for fl in flags if fl[0] == i):
            adj[('e',j)].add(('f',k)); adj[('f',k)].add(('e',j))
        assert all(len(v) == 2 for v in adj.values())
        vres.append(components(adj))
    for k in range(len(F)):
        adj = {('v',i): set() for i in range(len(V)) if (i,k) in vf}
        adj.update({('e',j): set() for j in range(len(E)) if (j,k) in ef})
        for i,j,_ in (fl for fl in flags if fl[2] == k):
            adj[('v',i)].add(('e',j)); adj[('e',j)].add(('v',i))
        assert all(len(v) == 2 for v in adj.values())
        fres.append(components(adj))
    assert all(x == vres[0] for x in vres)
    assert all(x == fres[0] for x in fres)
    P0,_,_,_ = generated_group(gens[1:],R)
    result = {'name': name, 'V': len(V), 'E': len(E), 'F': len(F), 'G': len(G),
              'flags': len(flags), 'L': max(map(len,words)),
              'vertex_stabilizer': len(Hv), 'complementary_vertex_group': len(P0),
              'vertex_residue_components': vres[0], 'face_residue_components': fres[0],
              'unit_ideal_certificates': len(CERTIFICATES)-before}
    internals = {'G':G,'points':points,'endpoints':endpoints,'facepoints':facepoints,
                 'gens':gens,'words':words}
    WITNESSES[name] = {'golden_ring': R.golden, 'modulus': R.modulus,
        'parameters': [a,b], 'generators': gens, 'group': G, 'shortest_words': words,
        'vertex_representatives': V, 'line_representatives': E, 'plane_representatives': F,
        'points': points, 'point_line_incidence': sorted(ve),
        'point_plane_incidence': sorted(vf), 'line_plane_incidence': sorted(ef),
        'flags': sorted(flags)}
    return result,internals


def pm(A, q):
    A = tuple(x % q for x in A)
    u = next(x for x in A if x)
    return tuple(x*pow(u,-1,q) % q for x in A)


def pmm(A,B,q):
    a,b,c,d=A; e,f,g,h=B
    return pm((a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h),q)


def pinv(A,q):
    a,b,c,d=A
    return pm((d,-b,-c,a),q)


def pgroup(gens,q):
    I=pm((1,0,0,1),q)
    G,seen=[I],{I}
    for g in G:
        for s in gens:
            h=pmm(g,s,q)
            if h not in seen:
                seen.add(h);G.append(h)
    return G


def projective_matrices(q):
    squares={x*x % q for x in range(1,q)}
    pgl,psl=set(),set()
    for A in product(range(q),repeat=4):
        a,b,c,d=A
        det=(a*d-b*c)%q
        if det:
            B=pm(A,q);pgl.add(B)
            if det in squares:
                psl.add(B)
    return sorted(pgl),sorted(psl)


def pcosets(G,H,q):
    reps,which=[],{}
    for g in G:
        if g in which:
            continue
        k=len(reps);reps.append(g)
        members={pmm(g,h,q) for h in H}
        assert len(members)==len(H) and not members.intersection(which)
        for h in members:
            which[h]=k
    assert len(which)==len(G)
    return reps,which


def compose(p,q):
    return tuple(p[q[i]] for i in range(len(q)))


def permutation_group(gens):
    I=tuple(range(len(gens[0])))
    G,seen=[I],{I}
    for g in G:
        for s in gens:
            h=compose(g,s)
            if h not in seen:
                seen.add(h);G.append(h)
    return G


def folded_78():
    q=13
    pgl,psl=projective_matrices(q)
    assert len(pgl)==2184 and len(psl)==1092
    I=pm((1,0,0,1),q)
    x=pm((0,1,12,0),q);y=pm((1,2,5,11),q)
    z=pinv(pmm(x,y,q),q);a=pm((1,10,5,12),q)
    assert set(pgroup((x,y),q))==set(psl)
    assert len(pgroup((x,),q))==2 and len(pgroup((y,),q))==3
    Z=pgroup((z,),q);K=pgroup((z,a),q)
    assert len(Z)==7 and len(K)==14 and a not in Z
    assert pmm(a,a,q)==I
    assert {pmm(pmm(a,h,q),pinv(a,q),q) for h in Z}==set(Z)
    old,oi=pcosets(psl,Z,q);new,ni=pcosets(psl,K,q)
    assert len(old)==156 and len(new)==78
    fold={i:ni[g] for i,g in enumerate(old)}
    assert all(sum(v==j for v in fold.values())==2 for j in range(78))
    assert all(oi[pmm(g,a,q)]!=oi[g] and ni[pmm(g,a,q)]==ni[g] for g in psl)
    oldedges={frozenset((oi[g],oi[pmm(g,x,q)])) for g in psl}
    oldfaces={frozenset((oi[g],oi[pmm(g,y,q)],oi[pmm(pmm(g,y,q),y,q)])) for g in psl}
    edges={frozenset(fold[v] for v in e) for e in oldedges}
    faces={frozenset(fold[v] for v in f) for f in oldfaces}
    assert len(oldedges)==len(edges)==546 and len(oldfaces)==len(faces)==364
    assert all(len(e)==2 for e in edges) and all(len(f)==3 for f in faces)
    assert all(frozenset(e) in edges for f in faces for e in combinations(f,2))
    assert all(sum(e<=f for f in faces)==2 for e in edges)
    flags={(v,e,f) for f in faces for e in edges if e<=f for v in e}
    assert len(flags)==2184
    C=pm((1,11,11,12),q)
    assert C in pgl and C not in psl and pmm(C,C,q)==I
    def sigma(g):
        return pmm(pmm(C,g,q),pinv(C,q),q)
    assert sigma(x)==x and sigma(z)==pinv(z,q)
    assert {sigma(h) for h in K}==set(K)
    S2=tuple(ni[sigma(g)] for g in new)
    Lx=tuple(ni[pmm(x,g,q)] for g in new)
    Lz=tuple(ni[pmm(z,g,q)] for g in new)
    S0=compose(Lx,S2);S1=compose(Lz,S2)
    gens=(S0,S1,S2);Id=tuple(range(78))
    assert all(compose(s,s)==Id for s in gens)
    def moved_set(s,A):
        return frozenset(s[v] for v in A)
    for s in gens:
        assert {moved_set(s,e) for e in edges}==edges
        assert {moved_set(s,f) for f in faces}==faces
    basev=ni[I]
    basee=frozenset((ni[I],ni[x]))
    basef=frozenset((ni[I],ni[y],ni[pmm(y,y,q)]))
    base=(basev,basee,basef)
    assert base in flags
    def move(s,fl):
        return (s[fl[0]],moved_set(s,fl[1]),moved_set(s,fl[2]))
    for rank,s in enumerate(gens):
        mf=move(s,base)
        assert [i for i in range(3) if mf[i]!=base[i]]==[rank]
    G=permutation_group(gens)
    assert len(G)==2184
    assert {move(g,base) for g in G}==flags
    link_patterns,residue_patterns=[],[]
    for v in range(78):
        adj={w:set() for e in edges if v in e for w in e if w!=v}
        radj={('e',e):set() for e in edges if v in e}
        radj.update({('f',f):set() for f in faces if v in f})
        for f in faces:
            if v not in f:
                continue
            u,w=sorted(f-{v})
            adj[u].add(w);adj[w].add(u)
            for e in edges:
                if v in e and e<=f:
                    radj[('e',e)].add(('f',f));radj[('f',f)].add(('e',e))
        assert all(len(x)==2 for x in adj.values())
        assert all(len(x)==2 for x in radj.values())
        link_patterns.append(components(adj));residue_patterns.append(components(radj))
    assert all(x==[7,7] for x in link_patterns)
    assert all(x==[14,14] for x in residue_patterns)
    P0=permutation_group(gens[1:])
    K0=[g for g in G if g[basev]==basev]
    assert len(P0)==14 and len(K0)==28
    WITNESSES['folded_78'] = {'prime':q,'x':x,'y':y,'z':z,'a':a,'outer_matrix':C,
        'PSL2':psl,'Z':Z,'K':K,'original_vertex_representatives':old,
        'folded_vertex_representatives':new,'fold':fold,
        'original_edges':sorted(sorted(e) for e in oldedges),
        'original_faces':sorted(sorted(f) for f in oldfaces),
        'edges':sorted(sorted(e) for e in edges),'faces':sorted(sorted(f) for f in faces),
        'rank_change_permutations':gens,'full_permutation_group':G}
    return {'V':78,'E':546,'F':364,'G':len(G),'flags':len(flags),
            'original_vertices':len(old),'vertex_stabilizer':len(K0),
            'complementary_vertex_group':len(P0),'vertex_map_fibre':2,
            'ordinary_link_components':[7,7],'vertex_residue_components':[14,14],
            'outer_matrix':[1,11,11,12], 'determinant_of_outer_matrix_mod_13':8}


def reject_false_control(condition, name):
    try:
        assert condition, name
    except AssertionError:
        return 'false assertion correctly rejected'
    raise AssertionError(('false control unexpectedly accepted',name))


def main():
    if not __debug__:
        raise RuntimeError('Assertions are proof obligations: do not run with -O.')
    Z,O=Ring(),Ring(golden=True)
    # Known-answer and false controls for the arithmetic-certificate mechanism.
    assert Z.bezout_one([(2,0),(3,0)]) is not None
    assert Z.bezout_one([(2,0),(4,0)]) is None
    assert O.bezout_one([(2,0),(-2,1)]) is not None
    assert O.bezout_one([(5,0),(-2,1)]) is None
    controls={'Z_ideal_2_3':'unit','Z_ideal_2_4':'correctly rejected',
              'O_ideal_2_t_minus_2':'unit','O_ideal_5_t_minus_2':'correctly rejected'}
    t,tp=(0,1),(-1,-1)
    rows=[('tetrahedron',Z,(-1,0),(-1,0),(4,6,4,24,6)),
          ('cube',Z,(0,0),(-1,0),(8,12,6,48,9)),
          ('octahedron',Z,(-1,0),(0,0),(6,12,8,48,9)),
          ('icosahedron',O,(-1,0),t,(12,30,20,120,15)),
          ('dodecahedron',O,t,(-1,0),(20,30,12,120,15)),
          ('great_icosahedron',O,(-1,0),tp,(12,30,20,120,15)),
          ('great_stellated_dodecahedron',O,tp,(-1,0),(20,30,12,120,15)),
          ('great_dodecahedron',O,t,tp,(12,30,12,120,9)),
          ('small_stellated_dodecahedron',O,tp,t,(12,30,12,120,9))]
    results=[];data={}
    for name,R,a,b,target in rows:
        result,internals=configuration(name,R,a,b)
        got=tuple(result[k] for k in ('V','E','F','G','L'))
        assert got==target,(name,got,target)
        assert len(result['vertex_residue_components'])==1
        assert len(result['face_residue_components'])==1
        special=[]
        for p in (2,3,5):
            mats={tuple((u%p,v%p) for u,v in g) for g in internals['G']}
            pts={tuple((u%p,v%p) for u,v in pt) for pt in internals['points']}
            assert len(mats)==result['G'] and len(pts)==result['V']
            special.append({'prime':p,'distinct_matrices':len(mats),'distinct_points':len(pts)})
        result['small_characteristic_reductions']=special
        results.append(result);data[name]=internals
    # Two geometrically independent, known combinatorial controls.
    tet=data['tetrahedron']
    assert set(tet['endpoints'])=={frozenset(e) for e in combinations(range(4),2)}
    assert set(tet['facepoints'])=={frozenset(f) for f in combinations(range(4),3)}
    cu=data['cube'];cube_vertices=set(product((0,1),repeat=3))
    assert {tuple(c[0] for c in p) for p in cu['points']}==cube_vertices
    assert set(cu['endpoints'])=={frozenset((i,j)) for i,j in combinations(range(8),2)
        if sum(x!=y for x,y in zip(cu['points'][i],cu['points'][j]))==1}
    controls['tetrahedron']='all 6 pairs and all 4 triples'
    controls['cube']='Boolean cube vertices, Hamming-distance-one edges'
    # Trace is derived from the actual face-turn matrices, not a row label.
    face_turns=[]
    for name,expected in [('great_dodecahedron',t),('small_stellated_dodecahedron',tp)]:
        s0,s1,_=data[name]['gens'];M=mm(s0,s1,O)
        trace=O.add(M[0],M[5])
        assert trace==expected
        assert (M[0],M[1],M[3],M[4],M[5],M[7])==(expected,(-1,0),(1,0),(1,0),(0,0),(0,0))
        face_turns.append({'name':name,'face_turn_trace':trace,
                           'face_winding':1 if trace==t else 2})
    # A deliberately false assertion: different golden rows always stay different.
    def t2_specialize(g):
        return tuple((u+2*v)%5 for u,v in g)
    left=[t2_specialize(g) for g in data['great_dodecahedron']['gens']]
    right=[t2_specialize(g) for g in data['small_stellated_dodecahedron']['gens']]
    assert left==right
    controls['golden_rows_distinct_after_t_equals_2']=reject_false_control(
        left!=right,'different golden rows remain different after t=2')
    ringfibres=[]
    for p in (2,3,5):
        Rp=Ring(True,p)
        elems=[Rp.element(a,b) for a,b in product(range(p),repeat=2)]
        nonunits=[r for r in elems if Rp.inverse_unit(r) is None]
        assert len(nonunits)==(5 if p==5 else 1)
        entry={'prime':p,'ring_size':len(elems),'nonunit_count':len(nonunits)}
        if p==5:
            eps=Rp.element(-2,1)
            assert eps!=Rp.zero and Rp.mul(eps,eps)==Rp.zero
            entry['nonzero_epsilon_square_zero']=True
        ringfibres.append(entry)
    R5=Ring(False,5)
    f5,_=configuration('F5_weak',R5,R5.element(1),R5.element(-1),record=False)
    assert tuple(f5[k] for k in ('V','E','F','G'))==(25,75,25,300)
    assert f5['vertex_stabilizer']==12 and f5['complementary_vertex_group']==6
    assert f5['vertex_residue_components']==[6,6]
    controls['F5_weak_residue_must_be_connected']=reject_false_control(
        len(f5['vertex_residue_components'])==1,'weak F5 vertex residue is connected')
    for p,target in ((3,12),(5,60)):
        pg,ps=projective_matrices(p)
        assert len(ps)==target and len(pg)==2*target
        controls[f'PSL2_F{p}_order']=target
    f78=folded_78()
    controls['folded_78_link_must_be_connected']=reject_false_control(
        len(f78['ordinary_link_components'])==1,'folded 78 vertex link is connected')
    # Recheck every certificate in isolation from enumeration before serialization.
    for cert in CERTIFICATES:
        RR=Z if cert['label'][0] in ('tetrahedron','cube','octahedron') else O
        assert RR.sum(RR.mul(x,y) for x,y in zip(cert['r'],cert['c']))==RR.one
    cp=Path('ring_incidence_certificates.json')
    cp.write_text(json.dumps(CERTIFICATES,sort_keys=True,separators=(',',':'))+'\n')
    wp=Path('ring_finite_witnesses.json')
    wp.write_text(json.dumps(WITNESSES,sort_keys=True,separators=(',',':'))+'\n')
    report={'provenance':'Independent reconstruction from definitions and statement-only targets; no prior proofs or scripts.',
            'model':'GPT-6 Astra Pro','reasoning_effort':'not separately exposed','human_check':False,
            'integral_models':results,'golden_face_turns':face_turns,'golden_ring_fibres':ringfibres,
            'F5_weak_configuration':f5,'folded_78_configuration':f78,'controls':controls,
            'certificate_count':len(CERTIFICATES),'certificate_sha256':hashlib.sha256(cp.read_bytes()).hexdigest(),
            'finite_witnesses_sha256':hashlib.sha256(wp.read_bytes()).hexdigest()}
    out=json.dumps(report,indent=2,sort_keys=True)+'\n'
    Path('ring_reproof_results.json').write_text(out)
    print(out,end='')


if __name__=='__main__':
    main()
