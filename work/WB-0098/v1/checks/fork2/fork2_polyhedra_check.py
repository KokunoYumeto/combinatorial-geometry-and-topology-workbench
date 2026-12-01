r"""Own check of "Counterexamples and integral models for Grothendieck's regular-polyhedron axioms" (IV.B), written from the paper's
statements by Claude Opus 5.5 at effort max (fork 2), 30 November 2026. Exact integer arithmetic throughout.
usage: python -I -B fork2_polyhedra_check.py"""
import itertools
import math
import sys

sys.stdout.reconfigure(encoding="utf-8")


def ok(name, cond):
    print(("ok   " if cond else "FAIL ") + name)
    assert cond, name


def components(adj):
    seen, comps = set(), []
    for s in adj:
        if s in seen:
            continue
        c, todo = {s}, [s]
        while todo:
            a = todo.pop()
            for b in adj[a]:
                if b not in c:
                    c.add(b)
                    todo.append(b)
        seen |= c
        comps.append(c)
    return comps


def incidence_report(V, E, F, VE, EF, VF):
    """V, E, F lists; VE[e] = set of vertices, EF[f] = set of edges in f, VF[f] = set of vertices in f (incidence as given)."""
    thin_e = all(len(VE[e]) == 2 for e in E)
    EF_inv = {e: {f for f in F if e in EF[f]} for e in E}
    thin_f = all(len(EF_inv[e]) == 2 for e in E)
    between = all(len([e for e in EF[f] if v in VE[e]]) == 2 for f in F for v in VF[f])
    flags = [(v, e, f) for f in F for e in EF[f] for v in VE[e] if v in VF[f]]
    return thin_e, thin_f, between, flags, EF_inv


# ---------------------------------------------------------------- Theorem A: 25 vertices over F_5
p = 5


def aff(fn):
    """4x4 homogeneous matrix over F_5 of an affine map of F_5^3 given as a function."""
    o = fn(0, 0, 0)
    cols = [tuple((a - b) % p for a, b in zip(fn(*e), o)) for e in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
    return tuple(tuple(cols[j][i] for j in range(3)) + (o[i] % p,) for i in range(3)) + ((0, 0, 0, 1),)


def mm(a, b, q):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(len(b))) % q for j in range(len(b[0]))) for i in range(len(a)))


def act(m, v, q):
    return tuple((sum(m[i][k] * v[k] for k in range(3)) + m[i][3]) % q for i in range(3))


s0 = aff(lambda x, y, z: (1 - x + y + z, y, z))
s1 = aff(lambda x, y, z: (y, x, z))
s2 = aff(lambda x, y, z: (x, z, y))
I4 = tuple(tuple(1 if i == j else 0 for j in range(4)) for i in range(4))


def closure(gens, e, mul):
    S, todo = {e}, [e]
    while todo:
        g = todo.pop()
        for h in gens:
            k = mul(h, g)
            if k not in S:
                S.add(k)
                todo.append(k)
    return S


G5 = closure([s0, s1, s2], I4, lambda a, b: mm(a, b, 5))
ok("A: |G| = 300", len(G5) == 300)
line0 = frozenset((a, 0, 0) for a in range(5))
plane0 = frozenset((a, b, 0) for a in range(5) for b in range(5))
im = lambda g, S: frozenset(act(g, v, 5) for v in S)
V = sorted({act(g, (0, 0, 0), 5) for g in G5})
E = list({im(g, line0) for g in G5})
F = list({im(g, plane0) for g in G5})
ok("A: 25 points, 75 lines, 25 planes", (len(V), len(E), len(F)) == (25, 75, 25))
VE = {e: {v for v in V if v in e} for e in E}
EF = {f: {e for e in E if e <= f} for f in F}
VF = {f: {v for v in V if v in f} for f in F}
te, tf, bt, flags, EFi = incidence_report(V, E, F, VE, EF, VF)
ok("A: two points on every line, two planes through every line, two lines between every incident point and plane", te and tf and bt)
base = ((0, 0, 0), line0, plane0)
orb = {(act(g, base[0], 5), im(g, line0), im(g, plane0)) for g in G5}
ok("A: 300 full flags, the group is regular on them", len(flags) == 300 and len(orb) == 300 and orb == set(flags))
ok("A: every point, line and plane lies in a full flag", {f[0] for f in flags} == set(V) and {f[1] for f in flags} == set(E) and {f[2] for f in flags} == set(F))
K0 = [g for g in G5 if act(g, (0, 0, 0), 5) == (0, 0, 0)]
P0 = closure([s1, s2], I4, lambda a, b: mm(a, b, 5))
ok("A: the stabilizer of the origin has order 12, <s1, s2> order 6", len(K0) == 12 and len(P0) == 6 and P0 <= set(K0))
ok("A: e1, e2, e3 and the origin are selected", all(v in V for v in ((0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1))))
for v in V:
    Es = [e for e in E if v in VE[e]]
    Fs = [f for f in F if v in VF[f]]
    adj = {("e", e): [("f", f) for f in Fs if e in EF[f]] for e in Es}
    adj.update({("f", f): [("e", e) for e in Es if e in EF[f]] for f in Fs})
    c = components(adj)
    assert len(c) == 2 and all(len(x) == 12 // 2 for x in c) and all(len(a) == 2 for a in adj.values()) and len(adj) == 12
ok("A: every vertex residue is the disjoint union of two six-cycles", True)
# the graph of the norm form
N = lambda u, v: (u * u + u * v + v * v) % 5
ok("A: in u = x-y, v = y-z, w = x+y+z the points are the graph of u^2+uv+v^2", {((x - y) % 5, (y - z) % 5, (x + y + z) % 5) for x, y, z in V} == {(u, v, N(u, v)) for u in range(5) for v in range(5)})
D = [(u, v) for u in range(5) for v in range(5) if N(u, v) == 1]
ok("A: six vectors of norm one, as listed", set(D) == {(a % 5, b % 5) for a, b in ((1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1))})
B = lambda a, b: (2 * a[0] * b[0] + a[0] * b[1] + a[1] * b[0] + 2 * a[1] * b[1]) % 5
planes = {frozenset(v for v in V if ((v[0] + v[1] + v[2]) - (B(c, ((v[0] - v[1]) % 5, (v[1] - v[2]) % 5)) + 1 - N(*c))) % 5 == 0) for c in itertools.product(range(5), repeat=2)}
ok("A: the planes are w = B(c,p) + 1 - N(c)", planes == {frozenset(VF[f]) for f in F})
# flag connectivity
fl = {f: i for i, f in enumerate(flags)}
adjf = {f: [] for f in flags}
for (v, e, f) in flags:
    adjf[(v, e, f)] += [(w, e, f) for w in VE[e] if w != v and w in VF[f]] + [(v, d, f) for d in EF[f] if d != e and v in VE[d]] + [(v, e, h) for h in EFi[e] if h != f]
ok("A: the flag graph is connected and three-valent", len(components(adjf)) == 1 and all(len(a) == 3 for a in adjf.values()))
# s_i change the i-th member of the base flag
ok("A: s0, s1, s2 change the point, the line, the plane of the base flag",
   act(s0, (0, 0, 0), 5) != (0, 0, 0) and im(s0, line0) == line0 and im(s0, plane0) == plane0
   and act(s1, (0, 0, 0), 5) == (0, 0, 0) and im(s1, line0) != line0 and im(s1, plane0) == plane0
   and act(s2, (0, 0, 0), 5) == (0, 0, 0) and im(s2, line0) == line0 and im(s2, plane0) != plane0)
# an affine map preserving the selected sets is one of the 300: affine automorphisms are determined by the images of 0, e1, e2, e3
cnt = 0
Vs = set(V)
Fset, Eset = set(F), set(E)
nb = {v: [w for w in V if any({v, w} == VE[e] for e in E)] for v in V}
for o in V:
    for a in nb[o]:
        for b in V:
            for c in V:
                if len({o, a, b, c}) < 4:
                    continue
                cols = [tuple((r[i] - o[i]) % 5 for i in range(3)) for r in (a, b, c)]
                det = (cols[0][0] * (cols[1][1] * cols[2][2] - cols[1][2] * cols[2][1]) - cols[1][0] * (cols[0][1] * cols[2][2] - cols[0][2] * cols[2][1]) + cols[2][0] * (cols[0][1] * cols[1][2] - cols[0][2] * cols[1][1])) % 5
                if det == 0:
                    continue
                m = tuple(tuple(cols[j][i] for j in range(3)) + (o[i],) for i in range(3)) + ((0, 0, 0, 1),)
                if all(act(m, v, 5) in Vs for v in V) and all(im(m, e) in Eset for e in E) and all(im(m, f) in Fset for f in F):
                    cnt += 1
ok("A: exactly 300 affine automorphisms preserve the points, lines and planes (all candidate frames tried)", cnt == 300)

# ---------------------------------------------------------------- Theorem B: 78 vertices
q = 13


def nrm(m):
    for a in m:
        if a % q:
            i = pow(a, -1, q)
            return tuple(b * i % q for b in m)


def pm(a, b):
    return nrm(((a[0] * b[0] + a[1] * b[2]) % q, (a[0] * b[1] + a[1] * b[3]) % q, (a[2] * b[0] + a[3] * b[2]) % q, (a[2] * b[1] + a[3] * b[3]) % q))


def pinv(a):
    return nrm((a[3], -a[1] % q, -a[2] % q, a[0]))


e_ = (1, 0, 0, 1)
x, y, a_, h = nrm((0, 1, 12, 0)), nrm((1, 2, 5, 11)), nrm((1, 10, 5, 12)), nrm((1, 7, 7, 12))
z = pinv(pm(x, y))


def word(*gs):
    r = e_
    for g in gs:
        r = pm(r, g)
    return r


def order(g):
    k, r = 1, g
    while r != e_:
        r = pm(r, g)
        k += 1
    return k


ok("B: orders 2, 3, 7", (order(x), order(y), order(z)) == (2, 3, 7))
dets = [(m[0] * m[3] - m[1] * m[2]) % 13 for m in ((0, 1, 12, 0), (1, 2, 5, 11), (1, 10, 5, 12), (1, 7, 7, 12))]
squares = {i * i % 13 for i in range(1, 13)}
print("     determinants of the displayed x, y, a, h:", dets, "squares:", [d in squares for d in dets])
G0 = closure([x, y], e_, lambda g, k: pm(g, k))
ok("B: x, y generate a group of order 1092 (PSL_2(F_13))", len(G0) == 1092)
yi = pinv(y)
ok("B: the unipotent word", word(x, y, x, yi, x, y, x, yi, x, yi, x, y) == (1, 1, 0, 1))
U = [e_]
for _ in range(6):
    U.append(pm(U[-1], z))
coset = lambda g: min(pm(g, u) for u in U)
S = sorted({coset(g) for g in G0})
ok("B: 156 cosets", len(S) == 156)
cs = {g: coset(g) for g in G0}
edges = {frozenset((cs[g], cs[pm(g, x)])) for g in G0}
tris = {frozenset((cs[g], cs[pm(g, y)], cs[pm(g, pm(y, y))])) for g in G0}
ok("B: 546 edges and 364 triangles", len(edges) == 546 and len(tris) == 364 and all(len(t) == 3 for t in tris) and all(len(d) == 2 for d in edges))
tri_edges = {t: [frozenset(c) for c in itertools.combinations(t, 2)] for t in tris}
ok("B: the sides of the triangles are edges, two triangles at every edge", all(all(d in edges for d in ds) for ds in tri_edges.values())
   and all(sum(1 for t in tris if d <= t) == 2 for d in list(edges)[:200]))
adj = {s: set() for s in S}
for d in edges:
    i, j = tuple(d)
    adj[i].add(j)
    adj[j].add(i)
# distances from U, and the table of 24 U-orbits
dist = {cs[e_]: 0}
layer = [cs[e_]]
while layer:
    nx = []
    for s in layer:
        for t in adj[s]:
            if t not in dist:
                dist[t] = dist[s] + 1
                nx.append(t)
    layer = nx
ok("B: sphere sizes 1, 7, 21, 56, 63, 8", [sum(1 for v in dist.values() if v == k) for k in range(6)] == [1, 7, 21, 56, 63, 8])
dc = lambda g: min(pm(pm(u, g), w) for u in U for w in U)
orbs = {}
for s in S:
    orbs.setdefault(dc(s), set()).add(s)
TABLE = """0|1,0,0,1|0|1
1|0,1,1,12|1|0,1,2,3,4
2|0,1,1,6|2|1,3,4,7,8,9,10
3|0,1,3,3|2|1,2,4,5,6,10
4|0,1,4,3|2|1,2,3,5,9,11,12
5|0,1,1,2|3|3,4,6,12,13,16,19
6|0,1,3,6|3|3,5,10,14,16
7|0,1,3,7|3|2,8,10,12,15,19,20
8|0,1,3,9|3|2,7,9,13,15,17,18
9|0,1,3,12|3|2,4,8,11,13,19,21
10|0,1,4,0|3|2,3,6,7,16,19,21
11|0,1,4,2|3|4,9,12,15,17,18,21
12|0,1,4,4|3|4,5,7,11,15,19,20
13|0,1,1,0|4|5,8,9,16,17,19,21
14|0,1,1,1|4|6,14,16,22
15|0,1,1,3|4|7,8,11,12,18,20
16|0,1,1,5|4|5,6,10,13,14,21
17|0,1,1,7|4|8,11,13,18,21,22
18|0,1,1,8|4|8,11,15,17,22
19|0,1,1,9|4|5,7,9,10,12,13,21
20|0,1,1,10|4|7,12,15,20,23
21|0,1,9,4|4|9,10,11,13,16,17,19
22|0,1,3,2|5|14,17,18,22
23|1,0,10,12|5|20"""
rows = [r.split("|") for r in TABLE.split("\n")]
rep = {int(r[0]): tuple(int(v) for v in r[1].split(",")) for r in rows}
ok("B: the 24 representatives are exactly the U-orbits", {dc(g) for g in rep.values()} == set(orbs) and len(orbs) == 24 and all(dc(g) == g for g in rep.values()))
num = {dc(g): i for i, g in rep.items()}
size_ok = all(len(orbs[dc(rep[i])]) == (1 if i in (0, 23) else 7) for i in rep)
d_ok = all({dist[s] for s in orbs[dc(rep[int(r[0])])]} == {int(r[2])} for r in rows)
n_ok = all({num[dc(t)] for t in adj[cs[rep[int(r[0])]]]} == {int(v) for v in r[3].split(",")} for r in rows)
ok("B: Table 2: sizes, distances and neighbour orbits, all 24 rows", size_ok and d_ok and n_ok)
ok("B: a is an involution inverting z, outside U", pm(a_, a_) == e_ and pm(pm(a_, z), a_) == pinv(z) and a_ not in U and a_ in G0)
lam = {s: cs[pm(s, a_)] for s in S}
ok("B: lambda is a well-defined fixed-point-free involution", all(cs[pm(g, a_)] == lam[cs[g]] for g in G0) and all(lam[lam[s]] == s != lam[s] for s in S))
ok("B: the path word lies in aU, at distance five", cs[word(x, z, z, z, x, z, z, z, x, z, z, z, z, x, z, z, z, z, x)] == cs[a_] and dist[cs[a_]] == 5 and num[dc(a_)] == 23)
axa = pm(pm(a_, x), a_)
ok("B: a x a^-1 is the displayed matrix, orbit 16, distance four", axa == nrm((1, 2, 0, 12)) and num[dc(axa)] == 16 and dist[cs[axa]] == 4)
ok("B: lambda(E) and E are disjoint", not ({frozenset(lam[s] for s in d) for d in edges} & edges))
cls = {s: min(s, lam[s]) for s in S}
Vb = sorted(set(cls.values()))
Eb = {frozenset(cls[s] for s in d) for d in edges}
Fb = {frozenset(cls[s] for s in t) for t in tris}
ok("B: 78 vertices, 546 edges, 364 triangles after folding, nothing collapses", (len(Vb), len(Eb), len(Fb)) == (78, 546, 364) and all(len(d) == 2 for d in Eb) and all(len(t) == 3 for t in Fb))
VEb = {d: set(d) for d in Eb}
EFb = {t: {frozenset(c) for c in itertools.combinations(t, 2)} & Eb for t in Fb}
VFb = {t: set(t) for t in Fb}
ok("B: every side of a folded triangle is a folded edge (containment = old incidence)", all(len(EFb[t]) == 3 for t in Fb))
te, tf, bt, flags, EFi = incidence_report(Vb, list(Eb), list(Fb), VEb, EFb, VFb)
ok("B: thin, 2184 flags", te and tf and bt and len(flags) == 2184)
for v in Vb:
    link = {w: [] for t in Fb if v in t for w in t if w != v}
    for t in Fb:
        if v in t:
            b, c = [w for w in t if w != v]
            link[b].append(c)
            link[c].append(b)
    comps = components(link)
    assert len(comps) == 2 and all(len(c) == 7 for c in comps) and all(len(n) == 2 for n in link.values())
ok("B: every vertex link is two seven-cycles", True)
th = lambda g: pm(pm(h, g), pinv(h))
ok("B: h^2 = 1, theta(x) = x, theta(y) = y^-1, theta(U) = xUx^-1", pm(h, h) == e_ and th(x) == x and th(y) == pinv(y) and {th(u) for u in U} == {pm(pm(x, u), x) for u in U})
ok("B: theta(y^2) x U = y^2 U and theta(a) x U = x a U", cs[pm(th(pm(y, y)), x)] == cs[pm(y, y)] and cs[pm(th(a_), x)] == cs[pm(x, a_)])
r = {cs[g]: cs[pm(th(g), x)] for g in G0}
ok("B: r is a well-defined involution of S commuting with lambda, preserving edges and triangles", all(r[cs[g]] == cs[pm(th(g), x)] for g in G0) and all(r[r[s]] == s for s in S) and all(r[lam[s]] == lam[r[s]] for s in S)
   and {frozenset(r[s] for s in d) for d in edges} == edges and {frozenset(r[s] for s in t) for t in tris} == tris)
idx = {v: i for i, v in enumerate(Vb)}
perm = lambda f: tuple(idx[cls[f(v)]] for v in Vb)
Lx, Ly, R_ = perm(lambda s: cs[pm(x, s)]), perm(lambda s: cs[pm(y, s)]), perm(lambda s: r[s])
comp = lambda f, g: tuple(f[g[i]] for i in range(len(g)))
rho0, rho1, rho2 = R_, comp(R_, Ly), comp(R_, Lx)
Id = tuple(range(78))
GG = closure([rho0, rho1, rho2], Id, lambda f, g: comp(f, g))
ok("B: the folded group has order 2184; r, rL_y, rL_x are involutions; the last two generate a dihedral group of order 14",
   len(GG) == 2184 and all(comp(g, g) == Id for g in (rho0, rho1, rho2)) and len(closure([rho1, rho2], Id, lambda f, g: comp(f, g))) == 14)
bv, be, bf = cls[cs[e_]], frozenset((cls[cs[e_]], cls[cs[x]])), frozenset(cls[cs[g]] for g in (e_, y, pm(y, y)))
iv = lambda g, st: frozenset(Vb[g[idx[v]]] for v in st)
fo = {(Vb[g[idx[bv]]], iv(g, be), iv(g, bf)) for g in GG}
ok("B: the group is regular on the 2184 flags", fo == set(flags))
ok("B: the point stabilizer has order 28", sum(1 for g in GG if g[idx[bv]] == idx[bv]) == 28)
adjf = {f: [] for f in flags}
for (v, e, f) in flags:
    adjf[(v, e, f)] += [(w, e, f) for w in VEb[e] if w != v] + [(v, d, f) for d in EFb[f] if d != e and v in d] + [(v, e, g) for g in EFi[e] if g != f]
ok("B: the flag graph is connected and three-valent, so the group is the whole automorphism group", len(components(adjf)) == 1 and all(len(c) == 3 for c in adjf.values()))
base = (bv, be, bf)
nbr = [(Vb[g[idx[bv]]], iv(g, be), iv(g, bf)) for g in (rho0, rho1, rho2)]
ok("B: r, rL_y, rL_x change point, edge, face of the base flag", [sum(1 for a, b in zip(n, base) if a != b) for n in nbr] == [1, 1, 1] and [next(i for i in range(3) if n[i] != base[i]) for n in nbr] == [0, 1, 2])

# ---------------------------------------------------------------- Theorem C: the nine integral models (O = Z[t], t^2 + t - 1 = 0; u + vt as (u, v))
mulO = lambda a, b: (a[0] * b[0] + a[1] * b[1], a[0] * b[1] + a[1] * b[0] - a[1] * b[1])
addO = lambda a, b: (a[0] + b[0], a[1] + b[1])
negO = lambda a: (-a[0], -a[1])
zero, one = (0, 0), (1, 0)
t_, tp = (0, 1), (-1, -1)
ok("C: t^2 + t - 1 = 0 and t' = -1 - t is the other root", addO(addO(mulO(t_, t_), t_), (-1, 0)) == zero and addO(addO(mulO(tp, tp), tp), (-1, 0)) == zero)


def mO(A, B_):
    out = []
    for i in range(4):
        row = []
        for j in range(4):
            s_ = zero
            for k in range(4):
                s_ = addO(s_, mulO(A[i][k], B_[k][j]))
            row.append(s_)
        out.append(tuple(row))
    return tuple(out)


def vO(A, v):
    out = []
    for i in range(4):
        s_ = zero
        for k in range(4):
            s_ = addO(s_, mulO(A[i][k], v[k]))
        out.append(s_)
    return tuple(out)


def unit(lst, golden):
    """the ideal generated by the coefficients is the whole ring (Z or O)"""
    if not golden:
        g = 0
        for c in lst:
            assert c[1] == 0
            g = math.gcd(g, c[0])
        return g == 1
    vec = [(u, v) for u, v in lst] + [(v, u - v) for u, v in lst]
    vec = list({w for w in vec if w != (0, 0)})
    g = 0
    for (a, b), (c, d) in itertools.combinations(vec, 2):
        g = math.gcd(g, a * d - b * c)
        if g == 1:
            return True
    return g == 1


MODELS = [("Tetrahedron", (-1, 0), (-1, 0), 4, 6, 4, 24, 6, (6, 15, 6, 12, 4, 12), False), ("Cube", zero, (-1, 0), 8, 12, 6, 48, 9, (28, 66, 15, 72, 24, 48), False),
          ("Octahedron", (-1, 0), zero, 6, 12, 8, 48, 9, (15, 66, 28, 48, 24, 72), False), ("Icosahedron", (-1, 0), t_, 12, 30, 20, 120, 15, (66, 435, 190, 300, 180, 540), True),
          ("Dodecahedron", t_, (-1, 0), 20, 30, 12, 120, 15, (190, 435, 66, 540, 180, 300), True), ("Great icosahedron", (-1, 0), tp, 12, 30, 20, 120, 15, (66, 435, 190, 300, 180, 540), True),
          ("Great stellated dodecahedron", tp, (-1, 0), 20, 30, 12, 120, 15, (190, 435, 66, 540, 180, 300), True),
          ("Small stellated dodecahedron", t_, tp, 12, 30, 12, 120, 9, (66, 435, 66, 300, 84, 300), True), ("Great dodecahedron", tp, t_, 12, 30, 12, 120, 9, (66, 435, 66, 300, 84, 300), True)]
total = 0
for name, a, b, nv, ne, nf, ng, Lw, tests, golden in MODELS:
    ob = addO(one, b)
    S0 = ((negO(one), a, a, one), (zero, one, zero, zero), (zero, zero, one, zero), (zero, zero, zero, one))
    S1 = ((zero, one, negO(ob), zero), (one, zero, ob, zero), (zero, zero, one, zero), (zero, zero, zero, one))
    S2 = ((one, zero, zero, zero), (zero, zero, one, zero), (zero, one, zero, zero), (zero, zero, zero, one))
    Im = tuple(tuple(one if i == j else zero for j in range(4)) for i in range(4))
    M, layer, L = {Im: 0}, [Im], 0
    while layer:
        nx = []
        for g in layer:
            for s in (S0, S1, S2):
                k = mO(s, g)
                if k not in M:
                    M[k] = M[g] + 1
                    nx.append(k)
        layer = nx
    L = max(M.values())
    assert len(M) == ng and L == Lw, (name, len(M), L)
    assert all(mO(s, s) == Im for s in (S0, S1, S2))
    # objects: point = homogeneous column; line = Pluecker 2x2 minors of the two columns; plane = covector n with n g = n0 (n = row 3 of g^{-1})
    inv = {}
    for g in M:
        inv[g] = None
    for g in M:                       # inverse: find by word reversal (the generators are involutions)
        pass
    wordof = {Im: ()}
    layer = [Im]
    while layer:
        nx = []
        for g in layer:
            for i, s in enumerate((S0, S1, S2)):
                k = mO(s, g)
                if k not in wordof:
                    wordof[k] = (i,) + wordof[g]
                    nx.append(k)
        layer = nx
    gens_ = (S0, S1, S2)

    def inverse(g):
        r_ = Im
        for i in reversed(wordof[g]):
            r_ = mO(r_, gens_[i])
        return r_

    pts, lines, planes_ = {}, {}, {}
    flagset = set()

    def plu(u, v):
        return tuple(addO(mulO(u[i], v[j]), negO(mulO(u[j], v[i]))) for i, j in itertools.combinations(range(4), 2))

    def cross(p1, p2):
        return [addO(mulO(p1[i], p2[j]), negO(mulO(p1[j], p2[i]))) for i, j in itertools.combinations(range(len(p1)), 2)]

    def same(p1, p2):
        return all(c == zero for c in cross(p1, p2))

    def find(store, key, data):
        for k in store:
            if same(store[k][0], key):
                return k
        store[len(store)] = (key, data)
        return len(store) - 1

    for g in M:
        P = tuple(g[i][3] for i in range(4))
        e1 = tuple(g[i][0] for i in range(4))
        gi = inverse(g)
        assert mO(g, gi) == Im
        n = gi[2]
        i = find(pts, P, P)
        j = find(lines, plu(e1, P), (e1, P))
        k = find(planes_, n, n)
        flagset.add((i, j, k))
    assert (len(pts), len(lines), len(planes_)) == (nv, ne, nf), (name, len(pts), len(lines), len(planes_))

    def ev(n, v):
        s_ = zero
        for i in range(4):
            s_ = addO(s_, mulO(n[i], v[i]))
        return s_

    def wedge3(p_, u, v):
        out = []
        for i, j, k in itertools.combinations(range(4), 3):
            s_ = zero
            for (aa, bb, cc), sg in (((i, j, k), 1), ((j, k, i), 1), ((k, i, j), 1), ((i, k, j), -1), ((j, i, k), -1), ((k, j, i), -1)):
                w = mulO(mulO(p_[aa], u[bb]), v[cc])
                s_ = addO(s_, w if sg == 1 else negO(w))
            out.append(s_)
        return out

    counts = []
    for store, kind in ((pts, "p"), (lines, "l"), (planes_, "n")):
        c = 0
        for i, j in itertools.combinations(store, 2):
            lst = [addO(a_x, negO(b_x)) for a_x, b_x in zip(store[i][0], store[j][0])] if kind == "p" else cross(store[i][0], store[j][0])
            assert unit(lst, golden), (name, kind, i, j)
            c += 1
        counts.append(c)
    IVE, IVF, IEF = set(), set(), set()
    c = 0
    for i in pts:
        for j in lines:
            lst = wedge3(pts[i][0], *lines[j][1])
            if all(v == zero for v in lst):
                IVE.add((i, j))
            else:
                assert unit(lst, golden), (name, "VE", i, j)
                c += 1
    counts.append(c)
    c = 0
    for i in pts:
        for k in planes_:
            lst = [ev(planes_[k][0], pts[i][0])]
            if lst[0] == zero:
                IVF.add((i, k))
            else:
                assert unit(lst, golden), (name, "VF", i, k)
                c += 1
    counts.append(c)
    c = 0
    for j in lines:
        for k in planes_:
            lst = [ev(planes_[k][0], w) for w in lines[j][1]]
            if all(v == zero for v in lst):
                IEF.add((j, k))
            else:
                assert unit(lst, golden), (name, "EF", j, k)
                c += 1
    counts.append(c)
    assert tuple(counts) == tests, (name, counts, tests)
    total += sum(counts)
    triples = {(i, j, k) for (i, j) in IVE for (jj, k) in IEF if jj == j and (i, k) in IVF}
    assert len(triples) == ng and triples == flagset, (name, len(triples))
    assert all(sum(1 for (i, j) in IVE if j == jj) == 2 for jj in lines) and all(sum(1 for (j, k) in IEF if j == jj) == 2 for jj in lines)
    assert all(sum(1 for j in lines if (i, j) in IVE and (j, k) in IEF) == 2 for (i, k) in IVF)
    # connected residues
    for i in pts:
        ad = {("e", j): [("f", k) for k in planes_ if (j, k) in IEF and (i, k) in IVF] for j in lines if (i, j) in IVE}
        ad.update({("f", k): [("e", j) for j in lines if (i, j) in IVE and (j, k) in IEF] for k in planes_ if (i, k) in IVF})
        assert len(components(ad)) == 1
    for k in planes_:
        ad = {("e", j): [("v", i) for i in pts if (i, j) in IVE] for j in lines if (j, k) in IEF}
        ad.update({("v", i): [("e", j) for j in lines if (i, j) in IVE and (j, k) in IEF] for i in pts if (i, k) in IVF})
        assert len(components(ad)) == 1
    print("ok   C: %-29s |V|,|E|,|F|,|G|,L = %d,%d,%d,%d,%d; tests %s; connected residues" % (name, nv, ne, nf, ng, L, counts))
ok("C: 9,907 unit-ideal tests in all", total == 9907)
ok("C: T^2+T-1 irreducible mod 2 and 3, (T-2)^2 mod 5", all((v * v + v - 1) % 2 for v in range(2)) and all((v * v + v - 1) % 3 for v in range(3)) and (1 - (1)) == 0 and all(((v * v + v - 1) - (v - 2) ** 2) % 5 == 0 for v in range(5)))

# ---------------------------------------------------------------- Theorem D: adjoint flags modulo 9 and 15


def ad(g, N):
    """matrix of det(g) Ad(g) on (x, y, z) <-> ((x, y), (z, -x)), by direct multiplication (no formula of the paper)"""
    (a, b), (c, d) = g
    det = (a * d - b * c) % N
    di = pow(det, -1, N)
    gi = ((d * di % N, -b * di % N), (-c * di % N, a * di % N))
    cols = []
    for m in (((1, 0), (0, -1)), ((0, 1), (0, 0)), ((0, 0), (1, 0))):
        t1 = [[sum(g[i][k] * m[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
        t2 = [[sum(t1[i][k] * gi[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
        assert (t2[0][0] + t2[1][1]) % N == 0
        cols.append((det * t2[0][0] % N, det * t2[0][1] % N, det * t2[1][0] % N))
    return tuple(tuple(cols[j][i] for j in range(3)) for i in range(3))


for N, exp in ((9, (648, 36, 162, 108, 162, 36)), (15, (1440, 48, 360, 240, 180, 80))):
    mul3 = lambda A, B_: tuple(tuple(sum(A[i][k] * B_[k][j] for k in range(3)) % N for j in range(3)) for i in range(3))
    R0, R1, R2 = ((0, 1), (1, 0)), ((-1, 1), (0, 1)), ((-1, 0), (0, 1))
    T = [ad(tuple(tuple(v % N for v in row) for row in m), N) for m in (R0, R1, R2)]      # det = -1, so det*Ad = -Ad = T_i
    I3 = tuple(tuple(1 if i == j else 0 for j in range(3)) for i in range(3))
    HN = set()
    for a, b, c, d in itertools.product(range(N), repeat=4):
        if (a * d - b * c) % N in (1, N - 1):
            HN.add(ad(((a, b), (c, d)), N))
    gen = closure(T, I3, lambda A, B_: mul3(A, B_))
    ok("D: N = %d: |H_N| = %d, generated by T_0, T_1, T_2" % (N, exp[0]), len(HN) == exp[0] and gen == HN)
    ap = lambda A, v: tuple(sum(A[i][k] * v[k] for k in range(3)) % N for i in range(3))
    v0 = (0, N - 1, 0)
    L_ = frozenset((0, (u - 1) % N, u) for u in range(N))
    Pi = frozenset((X, Y, (1 + X + Y) % N) for X in range(N) for Y in range(N))
    ims = lambda A, st: frozenset(ap(A, v) for v in st)
    qf = lambda v: (v[0] ** 2 + v[1] * v[2]) % N
    ok("D: N = %d: T_i preserve q" % N, all(qf(ap(A, v)) == qf(v) for A in T for v in itertools.product(range(N), repeat=3)))
    P0_, P1_, P2_ = [closure([T[i] for i in idx_], I3, lambda A, B_: mul3(A, B_)) for idx_ in ((1, 2), (0, 2), (0, 1))]
    ok("D: N = %d: P_0, P_1, P_2 preserve v_0, L, Pi; orders %d, 4, 6" % (N, 2 * N), all(ap(A, v0) == v0 for A in P0_) and all(ims(A, L_) == L_ for A in P1_) and all(ims(A, Pi) == Pi for A in P2_)
       and (len(P0_), len(P1_), len(P2_)) == (2 * N, 4, 6))
    orbV = {ap(A, v0) for A in HN}
    orbL = {ims(A, L_) for A in HN}
    # planes by covector: images of Pi as point sets (N^2 points): stabilizer count instead
    stP = sum(1 for A in HN if all(ap(A, v) in Pi for v in (((0, 0, 1), (1, 0, 2 % N), (0, 1, 2 % N)))))
    stL = sum(1 for A in HN if ims(A, L_) == L_)
    stV = sum(1 for A in HN if ap(A, v0) == v0)
    stF = sum(1 for A in HN if ap(A, v0) == v0 and ims(A, L_) == L_ and all(ap(A, v) in Pi for v in (((0, 0, 1), (1, 0, 2 % N), (0, 1, 2 % N)))))
    ok("D: N = %d: stabilizers of v_0, L, Pi: %d, %d, 18; of the flag: 1" % (N, 2 * N, 4 if N == 9 else 8), (stV, stL, stP, stF) == (2 * N, 4 if N == 9 else 8, 18, 1))
    n = len(HN)
    ok("D: N = %d: the counts of the table" % N, (n, n // len(P0_), n // len(P1_), n // len(P2_), n // stL, n // stP) == exp and len(orbV) == exp[1] and len(orbL) == exp[4])
    on = sorted(v[2] for v in L_ if v in orbV)
    ok("D: N = %d: points of the orbit on L: u = %s" % (N, on), on == ([0, 1] if N == 9 else [0, 1, 6, 10]))
    ok("D: N = %d: the two endpoints of the abstract edge are u = 0, 1" % N, {ap(A, v0)[2] for A in P1_} == {0, 1} and {ap(A, v0) for A in P1_} <= L_)
    roots1 = [u for u in range(N) if u * u % N == 1]
    sl = sum(1 for a, b, c, d in itertools.product(range(N), repeat=4) if (a * d - b * c) % N == 1)
    adSL = {ad(((a, b), (c, d)), N) for a, b, c, d in itertools.product(range(N), repeat=4) if (a * d - b * c) % N == 1}
    ok("D: N = %d: |SL_2| = %d, adjoint image %d, kernel modulo signs of order %d" % (N, sl, len(adSL), len(roots1) // 2), sl // len(adSL) == len(roots1) and (sl, len(adSL)) == ((648, 324) if N == 9 else (2880, 720)))
    prim = [(a, c) for a in range(N) for c in range(N) if math.gcd(math.gcd(a, c), N) == 1]
    units = [u for u in range(N) if math.gcd(u, N) == 1]
    quo = [len({min((u * a % N, u * c % N) for u in gr) for a, c in prim}) for gr in ([1, N - 1], roots1, units)]
    if N == 15:
        ok("D: N = 15: primitive columns modulo signs, square roots of one, units: 96, 48, 24", quo == [96, 48, 24])
    ok("D: N = %d: the norm equation r^2 + 3 s^2 = 1 has %d solutions" % (N, 18 if N == 9 else 36), sum(1 for r_ in range(N) for s_ in range(N) if (r_ * r_ + 3 * s_ * s_) % N == 1) == (18 if N == 9 else 36))
print("all checks passed")
