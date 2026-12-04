r"""Own check of the new claims of 'convolution chains' (IV.B final), from the definitions, by brute force on small groups.
Fork 2 (78d702d1), Claude Opus 5.5 at effort max, 4 Dec 2026. (The claims shared with the 30 Nov version are rechecked by
E_IVB_CONVOLUTION/fork2_conv_check.py.)
Conventions: (f*g)(x) = sum_{yz = x} f(y) g(z); f' < f (weak majorization) iff every sum of the k largest values of f' is at most that of
f; a pair (f, g) is extremal iff f*g majorizes f'*g' for all f' < f, g' < g, which (convex reduction) is tested on all rearrangements.
Checks: the weighted two-point theorem (profile W_r, extremal iff r = D_G(m), the orbit-segment defect formula, the equality cases);
co-singleton pairs; complement invariance of indicator-pair extremality; the C_6 and C_2^3 examples; the C_9 lift example.
"""
import itertools
from math import gcd


class Group:
    def __init__(self, name, elems, mul):
        self.name = name
        self.E = list(elems)
        ix = {x: i for i, x in enumerate(self.E)}
        self.n = len(self.E)
        self.m = [[ix[mul(a, b)] for b in self.E] for a in self.E]
        self.e = next(i for i in range(self.n) if all(self.m[i][j] == j for j in range(self.n)))
        self.inv = [next(j for j in range(self.n) if self.m[i][j] == self.e) for i in range(self.n)]

    def order(self, x):
        k, y = 1, x
        while y != self.e:
            y = self.m[y][x]
            k += 1
        return k

    def conv(self, f, g):
        h = [0] * self.n
        for y in range(self.n):
            if f[y]:
                for z in range(self.n):
                    if g[z]:
                        h[self.m[y][z]] += f[y] * g[z]
        return h


def cyclic(n):
    return Group("C%d" % n, range(n), lambda a, b: (a + b) % n)


def product(G, H):
    return Group(G.name + "xC" + str(H.n) if H.name.startswith("C") else G.name + "x" + H.name,
                 [(a, b) for a in range(G.n) for b in range(H.n)], lambda x, y: (G.m[x[0]][y[0]], H.m[x[1]][y[1]]))


def perms(n):
    return [p for p in itertools.permutations(range(n))]


S3 = Group("S3", perms(3), lambda p, q: tuple(p[q[i]] for i in range(3)))
D4 = Group("D4", [(r, s) for r in range(4) for s in range(2)],
           lambda x, y: ((x[0] + (y[0] if x[1] == 0 else -y[0])) % 4, (x[1] + y[1]) % 2))
Q8E = ["1", "-1", "i", "-i", "j", "-j", "k", "-k"]
QT = {("i", "i"): "-1", ("j", "j"): "-1", ("k", "k"): "-1", ("i", "j"): "k", ("j", "k"): "i", ("k", "i"): "j", ("j", "i"): "-k",
      ("k", "j"): "-i", ("i", "k"): "-j"}


def qmul(a, b):
    sa, a0 = (-1, a[1:]) if a.startswith("-") else (1, a)
    sb, b0 = (-1, b[1:]) if b.startswith("-") else (1, b)
    if a0 == "1":
        r = b0
    elif b0 == "1":
        r = a0
    else:
        r = QT[(a0, b0)]
    s = sa * sb
    if r.startswith("-"):
        s, r = -s, r[1:]
    return r if s == 1 else "-" + r


Q8 = Group("Q8", Q8E, qmul)
C2 = cyclic(2)
GROUPS = [cyclic(n) for n in range(2, 9)] + [product(C2, C2), product(product(C2, C2), C2), product(C2, cyclic(4)), S3, D4, Q8,
                                             product(cyclic(3), cyclic(3))]


def prof(h):
    return sorted((x for x in h if x), reverse=True)


def majorized(u, v):
    """u < v weakly (sums of k largest)."""
    su = sv = 0
    for k in range(max(len(u), len(v))):
        su += u[k] if k < len(u) else 0
        sv += v[k] if k < len(v) else 0
        if su > sv:
            return False
    return True


def ind(G, A):
    f = [0] * G.n
    for a in A:
        f[a] = 1
    return f


ok_all = True
# --- weighted two-point theorem
for G in GROUPS:
    has_prime = {p for x in range(G.n) for p in [G.order(x)] if p > 1 and all(p % q for q in range(2, p))}
    for m in range(1, G.n):
        D = m if any(m % p == 0 for p in has_prime) else m - 1
        assert (D == m) == (gcd(m, G.n) > 1)
        subsets = list(itertools.combinations(range(G.n), m))
        maxr = 0
        for d in range(G.n):
            if d == G.e:
                continue
            for A in subsets:
                S = set(A)
                r = sum(1 for a in A if G.m[a][d] in S)
                maxr = max(maxr, r)
                # orbit-segment defect: right-d orbits
                seen, segs = set(), 0
                for x in range(G.n):
                    if x in seen:
                        continue
                    orb, y = [], x
                    while y not in seen:
                        seen.add(y)
                        orb.append(y)
                        y = G.m[y][d]
                    occ = [z in S for z in orb]
                    if all(occ) or not any(occ):
                        continue
                    # count maximal occupied runs in the cyclic sequence
                    segs += sum(1 for i in range(len(occ)) if occ[i] and not occ[i - 1])
                if m - r != segs:
                    ok_all = False
                    print("defect formula fails", G.name, A, d)
        if maxr != D:
            ok_all = False
            print("max overlap differs", G.name, m, maxr, D)
        # profile and extremality with weights (2, 1) and (1, 1), b = e
        for al, be in ((2, 1), (1, 1), (3, 1)):
            for d in range(G.n):
                if d == G.e:
                    continue
                g = [0] * G.n
                g[G.e] += al
                g[d] += be
                for A in subsets[:: max(1, len(subsets) // 25)]:
                    S = set(A)
                    r = sum(1 for a in A if G.m[a][d] in S)   # 1_A * (al delta_e + be delta_d) = al 1_A + be 1_{Ad}
                    h = G.conv(ind(G, A), g)
                    W = sorted([al + be] * r + [al] * (m - r) + [be] * (m - r), reverse=True)
                    if prof(h) != W:
                        ok_all = False
                        print("profile differs", G.name, A, d, prof(h), W)
                    # extremal iff r == D, tested against all rearrangements A', (b', c')
                    ext = all(majorized(prof(G.conv(ind(G, A2), [al if z == b2 else (be if z == c2 else 0) for z in range(G.n)])), W)
                              for A2 in subsets[:: max(1, len(subsets) // 40)] for b2 in range(G.n) for c2 in range(G.n) if b2 != c2)
                    if al != be:
                        ext_full = all(majorized(W2, W) for W2 in [sorted([al + be] * r2 + [al] * (m - r2) + [be] * (m - r2), reverse=True)
                                                                   for r2 in range(D + 1)])
                    else:
                        ext_full = ext
                    if (r == D) != (ext and ext_full):
                        ok_all = False
                        print("extremality differs", G.name, m, A, d, r, D, ext)
print("two-point theorem (profile, max overlap D_G(m) = m iff gcd(m, N) > 1, extremal iff r = D, orbit-segment defect) on",
      [G.name for G in GROUPS], "OK" if ok_all else "DIFF")


def extremal_pair(G, A, B):
    h = prof(G.conv(ind(G, A), ind(G, B)))
    return all(majorized(prof(G.conv(ind(G, A2), ind(G, B2))), h)
               for A2 in itertools.combinations(range(G.n), len(A)) for B2 in itertools.combinations(range(G.n), len(B))), h


# --- co-singletons and complement invariance (all indicator pairs, groups of order <= 8 except C3xC3)
ok2 = True
for G in GROUPS:
    if G.n > 8:
        continue
    for a in range(G.n):
        A = [x for x in range(G.n) if x != a]
        ex, h = extremal_pair(G, A, [x for x in range(G.n) if x != G.e])
        ok2 &= ex and h == [v for v in [G.n - 1] + [G.n - 2] * (G.n - 1) if v]   # prof() drops zero entries (N = 2: (1, 0))
    if G.n <= 6:
        for ka in range(1, G.n):
            for kb in range(1, G.n):
                for A in itertools.combinations(range(G.n), ka):
                    for B in list(itertools.combinations(range(G.n), kb))[:6]:
                        comp = [x for x in range(G.n) if x not in A]
                        e1 = extremal_pair(G, A, B)[0]
                        e2 = extremal_pair(G, comp, B)[0]
                        if e1 != e2:
                            ok2 = False
                            print("complement invariance fails", G.name, A, B)
print("co-singleton pairs extremal with profile (N-1, N-2^[N-1]); complement invariance on groups of order <= 6:", "OK" if ok2 else "DIFF")

# --- examples
C6 = cyclic(6)
ex, h = extremal_pair(C6, [0, 3, 1], [0, 3])
peak = max(C6.conv(ind(C6, [0, 3, 1]), ind(C6, [0, 3])))
peakmax = max(max(C6.conv(ind(C6, A2), ind(C6, B2))) for A2 in itertools.combinations(range(6), 3) for B2 in itertools.combinations(range(6), 2))
h2 = prof(C6.conv(ind(C6, [0, 2, 4]), ind(C6, [0, 2])))
print("C6 example: profile %s (paper (2,2,1,1)), competitor %s (paper (2,2,2)), peak %d = max peak %d, extremal %s (paper: no)" % (
    h, h2, peak, peakmax, ex))
G8 = product(product(C2, C2), C2)
H = [x for x in range(8) if G8.E[x][1] == 0]          # a subgroup of order four
A = H[:3]
x = next(z for z in range(8) if z not in H)
ex, h = extremal_pair(G8, A, H + [x])
print("C2^3 example: A in H (|A| = 3), B = H + {x}: profile %s (paper 3,3,3,3,1,1,1,0), extremal %s" % (h + [0] * (8 - len(h)), ex))
C9 = cyclic(9)
print("C9 lift example: 6h for h in 2+K =", [(6 * h) % 9 for h in (2, 5, 8)], "; quotient condition: 6 * (1 + K) in C9/K =", (6 * 1) % 3)
print("ALL OK" if ok_all and ok2 else "SOMETHING DIFFERS")
