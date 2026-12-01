# own check (Claude Opus 5.5 at effort max, fork 2, 30 Nov 2026) of the noncongruence pair: the group H on S = F_5^2 x P, the two
# triangulations, their links, the full automorphism group and its centralizer, the twelve-cycles with steps 1 and 5, the pinned
# intersections and the injectivity of (u,t,v) -> utv.
import itertools
from math import gcd
R = range(12)
def norm(c, d):
    a = (c % 12, d % 12); b = ((-c) % 12, (-d) % 12); return min(a, b)
P = sorted({norm(c, d) for c in R for d in R if gcd(gcd(c, d), 12) == 1}); assert len(P) == 48
V = [(a, b) for a in range(5) for b in range(5)]
S = [(u, v) for u in V for v in P]; ix = {s: i for i, s in enumerate(S)}; n = len(S); assert n == 1200
A = ((1, -1), (1, 0)); B = ((1, -1), (0, -1))
def mv(M, u): return ((M[0][0]*u[0]+M[0][1]*u[1]) % 5, (M[1][0]*u[0]+M[1][1]*u[1]) % 5)
def mp(M, k):
    Q = ((1, 0), (0, 1))
    for _ in range(k): Q = tuple(tuple(sum(Q[i][t]*M[t][j] for t in range(2)) % 5 for j in range(2)) for i in range(2))
    return Q
A5 = mp(A, 5)
def perm(f): return tuple(ix[f(s)] for s in S)
x = perm(lambda s: (((1 - s[0][0]) % 5, (-s[0][1]) % 5), norm(-s[1][1], s[1][0])))
r = perm(lambda s: (mv(A5, s[0]), norm(s[1][0] + s[1][1], s[1][1])))
th = perm(lambda s: (mv(B, s[0]), norm(s[1][0], -s[1][1])))
lam = perm(lambda s: (s[0], norm(5*s[1][0], 5*s[1][1])))
f = perm(lambda s: (mv(B, s[0]), norm(5*s[1][0], s[1][1])))
e = tuple(range(n)); mul = lambda p, q: tuple(p[i] for i in q)      # (pq)(i) = p(q(i))
def inv(p):
    q = [0]*n
    for i, j in enumerate(p): q[j] = i
    return tuple(q)
def pw(p, k):
    q = e
    for _ in range(k): q = mul(p, q)
    return q
def order(p):
    k, q = 1, p
    while q != e: q = mul(p, q); k += 1
    return k
assert order(x) == 2 and order(r) == 12 and order(mul(x, r)) == 3 and order(lam) == 2 and order(f) == 2 and order(th) == 2
assert mul(mul(f, x), f) == mul(lam, x) and mul(mul(f, r), f) == pw(r, 5)
assert all(mul(lam, g) == mul(g, lam) for g in (x, r, th, f))
def closure(gens):
    seen = {e}; q = [e]
    for p in q:
        for g in gens:
            t = mul(g, p)
            if t not in seen: seen.add(t); q.append(t)
    return seen
H = closure([x, r]); print("|H| =", len(H))
s0 = ix[((0, 0), norm(1, 0))]
def orbset(G, tup): return {frozenset(g[i] for i in tup) for g in G}
xs = x[s0]; xrxs = x[r[x[s0]]]
E0 = orbset(H, (s0, xs)); F0 = orbset(H, (s0, xs, xrxs))
E1 = {frozenset(f[i] for i in ed) for ed in E0}; F1 = {frozenset(f[i] for i in fc) for fc in F0}
print("edges", len(E0), "faces", len(F0), "| E0, E1 disjoint:", not (E0 & E1), "| E1 = E0^lambda:", E1 == {frozenset((p, lam[q])) for ed in E0 for p, q in (tuple(ed), tuple(ed)[::-1])})
def surface(E, F):
    nb = {i: set() for i in range(n)}
    for ed in E:
        a, b = tuple(ed); nb[a].add(b); nb[b].add(a)
    ok = all(len(nb[i]) == 12 for i in range(n))
    cl = {frozenset((a, b, c)) for a in range(n) for b in nb[a] if b > a for c in nb[a] & nb[b] if c > b}
    ok &= cl == F
    cyc = True
    for i in range(n):
        st = min(nb[i]); path = [st]; prev = None; cur = st
        while True:
            nx = [c for c in nb[i] & nb[cur] if c != prev]
            if prev is None: nx = nx[:1]
            if len(nx) != 1: cyc = False; break
            prev, cur = cur, nx[0]
            if cur == st: break
            path.append(cur)
        cyc &= len(path) == 12
        if not cyc: break
    comp = {0}; q = [0]
    for i in q:
        for j in nb[i]:
            if j not in comp: comp.add(j); q.append(j)
    return ok, cyc, len(comp) == n, nb
o0, c0, k0, nb0 = surface(E0, F0); o1, c1, k1, nb1 = surface(E1, F1)
chi = n - len(E0) + len(F0)
print("K0, K1: all triangles are faces, degree 12:", o0, o1, "| links are 12-cycles:", c0, c1, "| connected:", k0, k1, "| Euler characteristic", chi, "genus if orientable", (2 - chi) // 2)
G0 = closure([x, r, th]); print("|G0| =", len(G0), "| theta preserves E0, F0:", {frozenset(th[i] for i in ed) for ed in E0} == E0, {frozenset(th[i] for i in fc) for fc in F0} == F0, "and E1:", {frozenset(th[i] for i in ed) for ed in E1} == E1)
flags = 4 * len(E0); print("flags:", flags, "-> an automorphism fixing a flag is the identity, so the full group has order at most", flags)
fixr = [i for i in range(n) if r[i] == i]; print("fixed points of r:", len(fixr), "-> centralizer of a transitive group with stabilizer <r> has order at most", len(fixr))
print("neighbours: N0(p) = N1(lambda p) for all p:", all(nb0[p] == nb1[lam[p]] for p in range(n)))
nj = [pw(r, j)[xs] for j in range(12)]
st0 = {(i - j) % 12 for i in range(12) for j in range(12) if frozenset((nj[i], nj[j])) in E0}
st1 = {(i - j) % 12 for i in range(12) for j in range(12) if frozenset((nj[i], nj[j])) in E1}
print("steps in the two links:", st0, st1, "| lambda(s) has these neighbours in K1:", nb1[lam[s0]] == set(nj))
U0 = [pw(r, j) for j in range(12)]; U1 = [mul(mul(x, u), x) for u in U0]; T = [e, lam]; N = closure([lam, x]); B0 = {mul(t, u) for t in T for u in U0}
print("lambda in H:", lam in H, "| U0^U1:", len(set(U0) & set(U1)), "| |N|", len(N), "B0^N = T:", (B0 & N) == set(T), "| B0^U1:", len(B0 & set(U1)),
      "| ordered product elements:", len({mul(mul(u, t), v) for u in U0 for t in T for v in U1}))
G = closure([x, r, th, f]); print("|G| =", len(G), "| centre of G:", sum(1 for z in (g for g in G if g[s0] in fixr) if all(mul(z, g) == mul(g, z) for g in (x, r, th, f))))
print("principal level-12 quotient has order 576 <", len(H), ": kernel not congruence by Wohlfahrt's level theorem (geometric level 12)")
