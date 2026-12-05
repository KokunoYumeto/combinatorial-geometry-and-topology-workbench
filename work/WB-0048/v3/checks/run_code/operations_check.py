"""Original finite checks for the 2 December 2026 operations revision.

Standard library only.  Permutations and matrices are constructed from their
definitions.  No saved certificate or earlier implementation is imported.
This is a current targeted check, not a proof-independent re-derivation.
"""
from itertools import permutations, product
from collections import Counter
import json


def closure(gens, multiply, identity):
    seen = {identity}
    queue = [identity]
    for a in queue:
        for b in gens:
            c = multiply(a, b)
            if c not in seen:
                seen.add(c)
                queue.append(c)
    return queue


def tetrahedral():
    identity = tuple(range(4))
    mul = lambda a, b: tuple(a[b[i]] for i in range(4))
    inv = lambda a: tuple(a.index(i) for i in range(4))
    even = lambda a: sum(a[i] > a[j] for i in range(4) for j in range(i+1, 4)) % 2 == 0
    group = [a for a in permutations(range(4)) if even(a)]
    pairs = [(a, b) for a in group for b in group if len(closure((a,b),mul,identity)) == 12]
    assert len(pairs) == 96
    index = {p: i for i, p in enumerate(pairs)}
    moves = (lambda a,b:(inv(a),b), lambda a,b:(inv(b),inv(a)),
             lambda a,b:(b,mul(inv(b),inv(a))))
    generators = [bytes(index[f(a,b)] for a,b in pairs) for f in moves]
    tables = [g + bytes(range(96,256)) for g in generators]
    full = closure(tables,lambda a,b:a.translate(b),bytes(range(96)))
    assert len(full) == 110592
    conjugate = lambda g,a: mul(mul(g,a),inv(g))
    inner_generators = [bytes(index[(conjugate(g,a),conjugate(g,b))] for a,b in pairs) for g in group]
    inner_classes = sorted({min(tuple(index[(conjugate(g,a),conjugate(g,b))] for g in group)) for a,b in pairs})
    # Quotients are computed as partitions, without choosing an abelianization.
    def quotient(conjugators):
        blocks = sorted({tuple(sorted(index[(conjugate(g,a),conjugate(g,b))] for g in conjugators)) for a,b in pairs})
        blocks = sorted(set(tuple(sorted(set(b))) for b in blocks))
        which = {p:i for i,b in enumerate(blocks) for p in b}
        perms = [tuple(which[g[b[0]]] for b in blocks) for g in generators]
        return blocks, closure(perms,lambda a,b:tuple(b[i] for i in a),tuple(range(len(blocks))))
    ib, iq = quotient(group)
    ob, oq = quotient(list(permutations(range(4))))
    assert (len(ib),len(iq),len(ob),len(oq)) == (8,48,4,24)
    # Four kernels are represented by one epimorphism per Aut(A4)-class.
    representatives = [pairs[b[0]] for b in ob]
    gx = tuple(a for a,b in representatives)
    gy = tuple(b for a,b in representatives)
    vmul = lambda a,b:tuple(mul(c,d) for c,d in zip(a,b))
    universal = closure((gx,gy),vmul,(identity,)*4)
    assert len(universal) == 2304
    v4 = {identity} | {a for a in group if mul(a,a)==identity}
    translations = [g for g in universal if all(a in v4 for a in g)]
    assert len(translations) == 256
    assert all(vmul(a,b)==vmul(b,a) for a in translations for b in translations)
    # The cube of the Nielsen transvection is the fixed inner word x^-1 y^3 x.
    for a,b in pairs:
        b3 = mul(mul(b,b),b)
        w = mul(mul(inv(a),b3),a)
        assert conjugate(w,a) == mul(a,b3)
        assert conjugate(w,b) == b
    orders = lambda a: next(n for n in range(1,13) if power(a,n,mul,identity)==identity)
    types = Counter(tuple(orders(z) for z in (a,b,inv(mul(a,b)))) for a,b in pairs)
    assert sorted(types.values()) == [24]*4
    return {"group_order":12,"generating_pairs":96,"types":{str(k):v for k,v in sorted(types.items())},
            "inner_classes":len(ib),"automorphism_classes":len(ob),
            "operation_orders":[len(full),len(iq),len(oq)],
            "universal_quotient_order":len(universal),"universal_translation_order":len(translations),
            "transvection_cube_inner_word_all_pairs":True}


def power(a,n,mul,one):
    ans=one
    for _ in range(n): ans=mul(ans,a)
    return ans


def unitriangular():
    slots=[(i,j) for i in range(5) for j in range(i+1,5)]
    pos={s:k for k,s in enumerate(slots)}
    def enc(entries): return sum(1<<pos[s] for s in entries)
    def bit(m,i,j): return int(i==j) if i>=j else (m>>pos[i,j])&1
    def mul(a,b):
        return sum((sum(bit(a,i,k)*bit(b,k,j) for k in range(i,j+1))%2)<<pos[i,j] for i,j in slots)
    matrices=[m for m in range(1024) if bit(m,0,1)==bit(m,1,2) and bit(m,2,3)==bit(m,3,4)]
    ix={m:i for i,m in enumerate(matrices)}
    table=[[ix[mul(a,b)] for b in matrices] for a in matrices]
    one=ix[0]
    mt=lambda a,b:table[a][b]
    inverses=[next(j for j in range(256) if mt(i,j)==one and mt(j,i)==one) for i in range(256)]
    powtab=[[power(i,n,mt,one) for n in range(9)] for i in range(256)]
    assert all(p[8]==one for p in powtab) and any(p[4]!=one for p in powtab)
    assert all(mt(powtab[a][4],b)==mt(b,powtab[a][4]) for a in range(256) for b in range(256))
    x=ix[enc(((0,1),(1,2)))]
    ys=[ix[enc(((2,3),(3,4))+(((1,4),) if t else ()))] for t in range(2)]
    assert all(len(closure((x,y),mt,one))==256 for y in ys)
    # Burnside basis theorem is independently checked here by full subgroup
    # generation for one pair in each orbit and by quotient ranks for all pairs.
    vec=lambda i:(bit(matrices[i],0,1),bit(matrices[i],2,3))
    pairs=[(a,b) for a in range(256) for b in range(256)
           if (vec(a)[0]*vec(b)[1]+vec(a)[1]*vec(b)[0])%2]
    pi={p:i for i,p in enumerate(pairs)}
    comm=lambda a,b:mt(mt(mt(a,b),inverses[a]),inverses[b])
    invval=lambda a,b:bit(matrices[comm(a,b)],0,4)^(bit(matrices[comm(a,b)],0,3)*bit(matrices[comm(a,b)],1,4))
    assert [invval(x,y) for y in ys]==[0,1]
    def moves(a,b):
        yield (inverses[b],inverses[a])
        yield (b,mt(inverses[b],inverses[a]))
        # S3 conjugates of powers in the first basis cover all three factors.
        for u in (3,5,7):
            yield (powtab[a][u],b)
            yield (a,powtab[b][u])
    unseen=set(range(len(pairs))); sizes=[]; orbit_invariants=[]
    while unseen:
        seed=next(iter(unseen)); seen={seed}; queue=[seed]; unseen.remove(seed)
        for i in queue:
            for p in moves(*pairs[i]):
                j=pi[p]
                assert invval(*p)==invval(*pairs[i])
                if j not in seen:
                    seen.add(j); unseen.remove(j); queue.append(j)
        sizes.append(len(seen)); orbit_invariants.append(sorted({invval(*pairs[i]) for i in seen}))
    assert sorted(sizes)==[12288,12288]
    assert all(len(closure(p,mt,one))==256 for p in [(x,ys[0]),(x,ys[1])])
    return {"group_order":256,"exponent":8,"fourth_powers_central":True,
            "generating_pairs":len(pairs),"elementary_orbits":sorted(sizes),
            "orbit_invariants":sorted(orbit_invariants),"witness_values":[0,1]}


if __name__ == "__main__":
    print(json.dumps({"A4":tetrahedral(),"H":unitriangular()},indent=2,sort_keys=True))
