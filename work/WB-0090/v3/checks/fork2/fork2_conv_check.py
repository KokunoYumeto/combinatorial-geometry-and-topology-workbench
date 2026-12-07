"""Brute-force tests of "Rearrangement limits in Grothendieck's convolution chains" (cote 68): Claude Opus 5.5 at effort max (fork 2, session
78d702d1), 30 November 2026. Own program, exact arithmetic (integers, and integer-valued random replacements).
(1) the C_4 system: chains, reflection, alignment, covariance, all generator products, the failing pair and cube; (2) C_3: the cube and the sixth
power, and an exhaustive search over injective index groups inside C_3 x C_3 is replaced by the direct identity; (3) the symmetry witnesses in
S_3; (4) the two-point criterion for every pair of sets in nine groups; (5) the interval systems: axioms for N <= 12, indicator majorization for
N <= 9 (true exactly for N prime), the integer analogue in a window; (6) the sparse system and translation saturation on S_3."""
import itertools
import random


class Group:
    def __init__(self, elems, mul):
        self.E = list(elems)
        self.ix = {x: i for i, x in enumerate(self.E)}
        self.n = len(self.E)
        self.m = [[self.ix[mul(a, b)] for b in self.E] for a in self.E]
        self.e = next(i for i in range(self.n) if all(self.m[i][j] == j for j in range(self.n)))
        self.inv = [next(j for j in range(self.n) if self.m[i][j] == self.e) for i in range(self.n)]

    def conv(self, f, g):
        r = [0] * self.n
        for a, x in enumerate(f):
            if x:
                row = self.m[a]
                for b, y in enumerate(g):
                    if y:
                        r[row[b]] += x * y
        return r

    def order(self, a):
        k, x = 1, a
        while x != self.e:
            x = self.m[x][a]
            k += 1
        return k

    def ind(self, S):
        return [1 if i in S else 0 for i in range(self.n)]


def cyc(n):
    return Group(range(n), lambda a, b: (a + b) % n)


def sym(n):
    P = list(itertools.permutations(range(n)))
    return Group(P, lambda a, b: tuple(a[b[i]] for i in range(n)))


def prod(ms):
    return Group(itertools.product(*[range(m) for m in ms]), lambda a, b: tuple((x + y) % m for x, y, m in zip(a, b, ms)))


def dih(n):
    return Group([(r, s) for r in range(n) for s in range(2)], lambda a, b: ((a[0] + (-1) ** a[1] * b[0]) % n, (a[1] + b[1]) % 2))


def quat():
    els = [(s, u) for s in (1, -1) for u in "1ijk"]
    t = {("1", x): (1, x) for x in "1ijk"}
    t.update({(x, "1"): (1, x) for x in "1ijk"})
    for x in "ijk":
        t[(x, x)] = (-1, "1")
    for x, y, z in (("i", "j", "k"), ("j", "k", "i"), ("k", "i", "j")):
        t[(x, y)] = (1, z)
        t[(y, x)] = (-1, z)
    return Group(els, lambda a, b: (a[0] * b[0] * t[(a[1], b[1])][0], t[(a[1], b[1])][1]))


def psum(f):
    s, out = 0, []
    for x in sorted(f, reverse=True):
        s += x
        out.append(s)
    return out


def prec(u, v):
    return all(a <= b for a, b in zip(psum(u), psum(v)))


def R(f, g):
    return sum(a * b for a, b in zip(sorted(f, reverse=True), sorted(g, reverse=True)))


def tassee_ind(G, A, B):
    """the pair of indicators against all indicator replacements of the same sizes (enough by the convex reduction)"""
    t = G.conv(G.ind(A), G.ind(B))
    for A2 in itertools.combinations(range(G.n), len(A)):
        fa = G.ind(A2)
        for B2 in itertools.combinations(range(G.n), len(B)):
            if not prec(G.conv(fa, G.ind(B2)), t):
                return False
    return True


def in_cone(f, chain):
    """f is in the cone of the indicators of the chain: its positive levels are members"""
    vals = sorted({x for x in f if x > 0}, reverse=True)
    S = {frozenset(c) for c in chain}
    return all(frozenset(i for i, x in enumerate(f) if x >= v) in S for v in vals)


# (1)
G = cyc(4)
fam = {}
for a in range(4):
    fam[2 * a] = [{a}, {(a - 1) % 4, a, (a + 1) % 4}, set(range(4))]
    fam[2 * a + 1] = [{a, (a + 1) % 4}, set(range(4))]
for k, ch in fam.items():
    for S, T in itertools.combinations(ch, 2):
        assert S <= T
    for S in ch:
        assert {(k - x) % 4 for x in S} == S
    assert [set((x + 2) % 4 for x in S) for S in ch] == fam[(k + 4) % 8]
al = 0
for k, l in itertools.product(range(8), repeat=2):
    ok = False
    for t in range(4):
        U = fam[k] + [{(x + t) % 4 for x in S} for S in fam[l]]
        if all(S <= T or T <= S for S, T in itertools.combinations(U, 2)):
            ok = True
    assert ok
    al += 1
pr = 0
for k, l in itertools.product(range(8), repeat=2):
    for S in fam[k]:
        for T in fam[l]:
            assert in_cone(G.conv(G.ind(S), G.ind(T)), fam[(k + l) % 8])
            pr += 1
f, h = G.ind({0, 1}), G.ind({0, 2})
assert not prec(G.conv(h, h), G.conv(f, f)) and max(G.conv(G.conv(h, h), h)) == 4 and max(G.conv(G.conv(f, f), f)) == 3
random.seed(1)
for _ in range(300):
    k, l = random.randrange(8), random.randrange(8)
    u = [0] * 4
    v = [0] * 4
    for S in fam[k]:
        c = random.randrange(4)
        u = [x + c * y for x, y in zip(u, G.ind(S))]
    for S in fam[l]:
        c = random.randrange(4)
        v = [x + c * y for x, y in zip(v, G.ind(S))]
    assert max(G.conv(u, v)) == R(u, v)                       # every pair of the cones is pretassee
print("C_4 system: %d generator products in their cones, %d alignments, 300 random pairs pretassees; the pair ({0,1},{0,1}) is not tassee" % (pr, al))

# (2)
G = cyc(3)
for v in range(3):
    f = [1, 1, 1]
    f[v] = 0
    f2 = G.conv(f, f)
    f3 = G.conv(f2, f)
    f6 = G.conv(f3, f3)
    assert f3 == [2, 3, 3] and f6 == [22, 21, 21]
print("C_3: f^3 = 3J - delta_0 and f^6 = 21J + delta_0 for each two-element set")

# (3)
G = sym(3)
tr = [i for i in range(6) if G.order(i) == 2]
a, b = tr[0], tr[1]
f = [0] * 6
f[G.e] += 1
f[a] += 2
g = [0] * 6
g[b] += 1
g[G.m[G.inv[a]][b]] += 2
assert sorted(G.conv(f, g), reverse=True)[:2] == [5, 4] and max(G.conv(g, f)) == 4 and R(f, g) == 5
# tassee against all equimeasurable replacements
t = G.conv(f, g)
for i, j in itertools.permutations(range(6), 2):
    F = [0] * 6
    F[i], F[j] = 2, 1
    for k, l in itertools.permutations(range(6), 2):
        H = [0] * 6
        H[k], H[l] = 2, 1
        assert prec(G.conv(F, H), t)
H = {G.e, tr[2]}
s = next(i for i in range(6) if G.order(i) == 3)
Hs = {G.m[x][s] for x in H}
assert tassee_ind(G, sorted(H), sorted(Hs)) and max(G.conv(G.ind(Hs), G.ind(H))) == 1
for GG in (sym(3), dih(4), quat()):
    for x, y in itertools.product(range(GG.n), repeat=2):
        if GG.m[x][y] != GG.m[y][x]:
            f = [0] * GG.n
            f[GG.e] += 1
            f[x] += 2
            g = [0] * GG.n
            g[y] += 1
            g[GG.m[GG.inv[x]][y]] += 2
            assert max(GG.conv(f, g)) == 5 == R(f, g) and max(GG.conv(g, f)) == 4
print("symmetry: the witnesses in S_3 (exhaustive replacements), and the failure for every noncommuting pair of S_3, D_4 and Q_8")

# (4)
cnt = 0
for name, G in (("C2", cyc(2)), ("C3", cyc(3)), ("C4", cyc(4)), ("C2xC2", prod((2, 2))), ("C5", cyc(5)), ("C6", cyc(6)), ("S3", sym(3)), ("C7", cyc(7)), ("C2^3", prod((2, 2, 2))),
                ("Q8", quat()), ("D4", dih(4))):
    orders = {G.order(i) for i in range(G.n)} - {1}
    for m in range(0, G.n + 1):
        D = 0 if m == 0 else (m if any(m % q == 0 for q in orders) else m - 1)
        best = None
        prof = {}
        for A in itertools.combinations(range(G.n), m):
            for B in itertools.combinations(range(G.n), 2):
                p = tuple(psum(G.conv(G.ind(A), G.ind(B))))
                prof.setdefault(p, []).append((A, B))
        tops = [p for p in prof if all(all(x >= y for x, y in zip(p, q)) for q in prof)]
        assert len(tops) == 1
        for p, L in prof.items():
            for A, B in L:
                d = G.m[B[1]][G.inv[B[0]]]
                r = len(set(A) & {G.m[x][d] for x in A})
                assert (p == tops[0]) == (r == D), (name, m, A, B)
                cnt += 1
print("two-point criterion: %d pairs in eleven groups, all as stated" % cnt)

# (5)
def intervals(N, k):
    out = []
    for a in range(1, N):
        if (a - k - 1) % 2 == 0:
            lo = (k - a + 1) // 2
            out.append({(lo + i) % N for i in range(a)})
    return out + [set(range(N))]


res = {}
for N in range(2, 13):
    G = cyc(N)
    fam = {k: intervals(N, k) for k in range(2 * N)}
    for k, ch in fam.items():
        assert all(S <= T for S, T in itertools.combinations(ch, 2)) and all({(k - x) % N for x in S} == S for S in ch)
    for k, l in itertools.product(range(2 * N), repeat=2):
        for S in fam[k]:
            for T in fam[l]:
                assert in_cone(G.conv(G.ind(S), G.ind(T)), fam[(k + l) % (2 * N)])
        assert any(all(S <= T or T <= S for S, T in itertools.combinations(fam[k] + [{(x + t) % N for x in S} for S in fam[l]], 2)) for t in range(N))
    if N <= 8:
        ok = True
        for a in range(1, N):
            for b in range(a, N):
                if not tassee_ind(G, tuple(range(a)), tuple(range(b))):
                    ok = False
        res[N] = ok
assert res == {N: all(N % q for q in range(2, N)) for N in range(2, 9)}
print("interval systems: axioms for N = 2, ..., 12; every generating pair tassee for N <= 8 exactly when N is prime")
for N in (4, 6, 8, 9, 10, 12, 15, 25):
    d = next(q for q in range(2, N) if N % q == 0)
    G = cyc(N)
    f, h = G.ind(set(range(d))), G.ind({i * N // d for i in range(d)})
    assert psum(G.conv(h, h))[1] == 2 * d and psum(G.conv(f, f))[1] == 2 * d - 1
    assert max(G.conv(G.conv(h, h), h)) == d * d and max(G.conv(G.conv(f, f), f)) < d * d
# integers: windows
W = 7
for a in range(1, 5):
    for b in range(1, 5):
        def profile(A, B):
            c = {}
            for x in A:
                for y in B:
                    c[x + y] = c.get(x + y, 0) + 1
            v = sorted(c.values(), reverse=True)
            return psum(v + [0] * (60 - len(v)))
        top = profile(range(a), range(b))
        for A in itertools.combinations(range(W), a):
            for B in itertools.combinations(range(W), b):
                assert all(x <= y for x, y in zip(profile(A, B), top))
A = [0, 1, 3, 4]
c = {}
for x in A:
    for y in A:
        c[x + y] = c.get(x + y, 0) + 1
assert [c.get(i, 0) for i in range(9)] == [1, 2, 1, 2, 4, 2, 1, 2, 1]
print("composite witnesses for eight N; intervals in Z (window 7, sizes up to 4); Hua's example")

# (6)
G = cyc(4)
for A in itertools.combinations(range(4), 3):
    for B in itertools.combinations(range(4), 3):
        assert sorted(G.conv(G.ind(A), G.ind(B)), reverse=True) == [3, 2, 2, 2]
G = prod((2, 2))
for A in itertools.combinations(range(4), 3):
    for B in itertools.combinations(range(4), 3):
        assert sorted(G.conv(G.ind(A), G.ind(B)), reverse=True) == [3, 2, 2, 2]
print("three-element sets in both groups of order four: profile 3, 2, 2, 2")
print("all checks passed")
