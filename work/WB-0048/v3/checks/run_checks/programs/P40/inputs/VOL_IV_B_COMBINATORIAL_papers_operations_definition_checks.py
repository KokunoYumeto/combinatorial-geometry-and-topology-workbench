#!/usr/bin/env python3
"""Independent exact enumeration from H2 matrices and even permutations.
Standard library only; no external inputs, tables, or target-order stopping rule.
Run in an empty folder containing this file: python -I -S <this file>.
"""
from itertools import permutations
from collections import Counter
from pathlib import Path
from math import lcm, factorial
import json
if not __debug__: raise RuntimeError('Assertions must be enabled')

def group_data(elements,multiply,identity):
    ind={x:i for i,x in enumerate(elements)}
    tab=[[ind[multiply(a,b)] for b in elements] for a in elements]
    e=ind[identity]
    inv=[next(j for j in range(len(elements)) if tab[i][j]==e and tab[j][i]==e) for i in range(len(elements))]
    def power(x,n):
        y=e
        while n:
            if n&1:y=tab[y][x]
            x=tab[x][x];n//=2
        return y
    def closure(gens):
        seen={e};todo=[e]
        for a in todo:
            for g in gens:
                b=tab[g][a]
                if b not in seen:seen.add(b);todo.append(b)
        return seen
    return ind,tab,e,inv,power,closure

def operations(pair,tab,inv,power,units):
    a,b=pair
    out=[(b,inv[tab[a][b]]),(inv[b],inv[a])]
    out.extend((power(a,u),b) for u in units)
    out.extend((a,power(b,u)) for u in units)
    return out

def orbit(seed,tab,inv,power,units):
    seen={seed};todo=[seed]
    for p in todo:
        for q in operations(p,tab,inv,power,units):
            if q not in seen:seen.add(q);todo.append(q)
    return seen

def perm_group(gens,degree,return_elements=False):
    identity=bytes(range(degree));seen={identity};todo=[identity]
    for a in todo:
        for g in gens:
            b=bytes(g[x] for x in a)
            if b not in seen:seen.add(b);todo.append(b)
        if len(seen)>2000000:raise RuntimeError('Independent safety guard reached')
    return seen if return_elements else len(seen)

def induced(gens,classes,degree):
    owner={x:i for i,c in enumerate(classes) for x in c};assert len(owner)==degree
    ans=[]
    for g in gens:
        q=[]
        for c in classes:
            images={owner[g[x]] for x in c};assert len(images)==1;q.append(images.pop())
        assert len(set(q))==len(classes);ans.append(bytes(q))
    return ans

def permutation_order(g):
    used=set();o=1
    for a in range(len(g)):
        if a in used:continue
        k=0;b=a
        while b not in used:used.add(b);k+=1;b=g[b]
        o=lcm(o,k)
    return o

def main():
    coords=[(i,j) for i in range(5) for j in range(i+1,5)];pos={q:k for k,q in enumerate(coords)}
    bit=lambda a,i,j:(a>>pos[i,j])&1
    def mul(a,b):
        c=a^b
        for i,j in coords:
            v=0
            for k in range(i+1,j):v^=bit(a,i,k)&bit(b,k,j)
            c^=v<<pos[i,j]
        return c
    H=[a for a in range(1<<10) if bit(a,0,1)==bit(a,1,2) and bit(a,2,3)==bit(a,3,4)]
    ind,t,e,inv,powr,closure=group_data(H,mul,0);assert len(H)==256
    X=(1<<pos[0,1])|(1<<pos[1,2]);Y0=(1<<pos[2,3])|(1<<pos[3,4]);Y1=Y0|(1<<pos[1,4])
    p0=(ind[X],ind[Y0]);p1=(ind[X],ind[Y1])
    assert len(closure(p0))==len(closure(p1))==len(H)
    orders=[]
    for a in range(len(H)):
        j=1;b=a
        while b!=e:b=t[a][b];j+=1
        orders.append(j)
    exponent=lcm(*orders);assert exponent==8
    genpairs={(a,b) for a in range(len(H)) for b in range(len(H)) if len(closure((a,b)))==len(H)}
    o0=orbit(p0,t,inv,powr,[3,5]);o1=orbit(p1,t,inv,powr,[3,5])
    assert not o0&o1 and o0|o1==genpairs
    conjugate=lambda a,g:t[t[g][a]][inv[g]]
    inner0={(conjugate(p0[0],g),conjugate(p0[1],g)) for g in range(len(H))}
    inner1={(conjugate(p1[0],g),conjugate(p1[1],g)) for g in range(len(H))}
    assert inner0<=o0 and inner1<=o1
    for p,o in [(p0,o0),(p1,o1)]:
        assert (inv[p[0]],p[1]) in o
        assert (p[1],inv[t[p[0]][p[1]]]) in o
    rejected_H=[]
    for label,condition in [('elementary_transitivity',p1 in o0),('inner_merges_orbits',bool(inner1&o0))]:
        try:assert condition
        except AssertionError:rejected_H.append(label)
        else:raise AssertionError('False control unexpectedly passed')
    Hrecord={'order':len(H),'exponent':exponent,'generating_pairs':len(genpairs),'operation_orbit_sizes':sorted([len(o0),len(o1)]),'seed_matrices_as_10bit_integers':[X,Y0,Y1],'seed_inner_orbit_sizes':[len(inner0),len(inner1)],'simultaneous_inner_conjugation_preserves_both_operation_orbits':True,'false_controls_rejected':rejected_H}
    even=lambda p:sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))%2==0
    A=[p for p in permutations(range(4)) if even(p)];compose=lambda a,b:tuple(a[b[i]] for i in range(4))
    ai,at,ae,ainv,apow,aclosure=group_data(A,compose,tuple(range(4)))
    pairs=sorted((a,b) for a in range(12) for b in range(12) if len(aclosure((a,b)))==12);pi={p:i for i,p in enumerate(pairs)};assert len(pairs)==96
    gens=[]
    for j in range(4):
        g=bytes(pi[operations(p,at,ainv,apow,[5])[j]] for p in pairs)
        assert len(set(g))==len(pairs);gens.append(g)
    total=perm_group(gens,len(pairs))
    def conjugation_class(p,conjugators):
        result=set()
        for g in conjugators:
            gi=tuple(g.index(i) for i in range(4));q=tuple(ai[compose(compose(g,A[a]),gi)] for a in p);result.add(pi[q])
        return frozenset(result)
    inner=sorted({conjugation_class(p,A) for p in pairs},key=lambda c:min(c))
    outer=sorted({conjugation_class(p,list(permutations(range(4)))) for p in pairs},key=lambda c:min(c))
    ig=induced(gens,inner,96);og=induced(gens,outer,96);IG=perm_group(ig,len(inner),True);OG=perm_group(og,len(outer),True)
    assert len(inner)==8 and len(outer)==4 and len(IG)==48 and len(OG)==24
    vectors=[(a,b) for a in range(3) for b in range(3) if (a,b)!=(0,0)];vi={v:i for i,v in enumerate(vectors)};GL=[]
    for a in range(3):
      for b in range(3):
       for c in range(3):
        for d in range(3):
         if (a*d-b*c)%3:GL.append(bytes(vi[((a*x+b*y)%3,(c*x+d*y)%3)] for x,y in vectors))
    GLset=set(GL);assert len(GLset)==48
    identification=None
    for rest in permutations(range(1,8)):
        f=(0,)+rest;fi=[f.index(j) for j in range(8)]
        if all(bytes(f[g[fi[j]]] for j in range(8)) in GLset for g in ig):identification=f;break
    assert identification is not None
    innerowner={x:i for i,c in enumerate(inner) for x in c};projection=[]
    for c in outer:
        subset={innerowner[x] for x in c};assert len(subset)==2;vs=[vectors[identification[j]] for j in subset]
        assert all((vs[0][j]+vs[1][j])%3==0 for j in [0,1]);projection.append(sorted(subset))
    Arec={'group_order':12,'generating_pairs':96,'operation_image_order':total,'inner_class_count':8,'inner_image_order':len(IG),'automorphism_class_count':4,'automorphism_image_order':len(OG),'inner_degree8_generators':[list(g) for g in ig],'inner_class_to_nonzero_F3_vector':[vectors[identification[i]] for i in range(8)],'outer_antipodal_partition':projection,'inner_image_element_orders':dict(sorted(Counter(permutation_order(g) for g in IG).items())),'full_image_transitive':len(orbit(pairs[0],at,ainv,apow,[5]))==96}
    assert perm_group([bytes([1,0,2]),bytes([1,2,0])],3)==6
    assert total!=factorial(96);Arec['false_controls_rejected']=['elementary_image_is_full_symmetric_group']
    output={'method':'fresh exact definitions; standard library; no source programs or saved tables','H2':Hrecord,'A4':Arec};raw=json.dumps(output,indent=2,sort_keys=True)+'\n'
    Path('VOL_IV_B_COMBINATORIAL_papers_operations_definition_results.json').write_text(raw);print(raw,end='')
if __name__=='__main__':main()
