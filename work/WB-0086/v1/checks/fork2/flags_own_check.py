r"""Own check of the finite claims of 'Grothendieck's finite cartographic sets' (IV.B final, cartographic_flags), from the
definitions. Fork 2 (78d702d1), Claude Opus 5.5 at effort max, 4 Dec 2026.
- Prop 4.2: F = {a, b}, sigma_0 = sigma_1 = sigma_2 = the transposition: relations of G_2, F_1 a singleton, (S) fails, chamber counts.
- Prop 8.1: the six-edge circle mapped to the three-edge circle with vertex images 0,1,2,0,2,1,0: a covering on the open 1-stratum,
  folds at v0 and v3, degree 0.
- Prop 8.2: the double of a p-gon: the three involutions, freeness, distant commutation; reduction mod q equivariant; (S) and (R) for
  X_p; the top-cell orbits of sizes 2p and 2q (the bijectivity (6) fails).
"""
import itertools


def orbits(F, gens):
    seen, out = set(), []
    for x in F:
        if x in seen:
            continue
        orb, st = {x}, [x]
        while st:
            y = st.pop()
            for g in gens:
                z = g(y)
                if z not in orb:
                    orb.add(z)
                    st.append(z)
        seen |= orb
        out.append(frozenset(orb))
    return out


def check_G(F, s):
    n = len(s) - 1
    ok = all(s[i](s[i](x)) == x for i in range(n + 1) for x in F)
    free = all(s[i](x) != x for i in range(n + 1) for x in F)
    comm = all(s[i](s[j](x)) == s[j](s[i](x)) for i in range(n + 1) for j in range(n + 1) if abs(i - j) >= 2 for x in F)
    return ok, free, comm


# Prop 4.2
F = ["a", "b"]
t = lambda x: "b" if x == "a" else "a"
s = [t, t, t]
print("Prop 4.2: involutions/free/distant commutation:", check_G(F, s))
F1 = orbits(F, [s[2]])
print("  F_1 = F/<sigma_2> has %d element(s); induced sigma_0 fixes it: (S) at i = 1 needs two points -> fails" % len(F1))
# chamber space K_2(F): vertices of color k = orbits of <sigma_j : j != k>; edges of colors {k,l} = orbits of sigma_m (m missing); faces = F
V = sum(len(orbits(F, [s[j] for j in range(3) if j != k])) for k in range(3))
E = sum(len(orbits(F, [s[m]])) for m in range(3))
print("  chamber face counts (V, E, F) = (%d, %d, %d), Euler characteristic %d (paper (3, 3, 2), a two-sphere)" % (V, E, len(F), V - E + len(F)))

# Prop 8.1
img = [0, 1, 2, 0, 2, 1]
edges = [(img[k], img[(k + 1) % 6]) for k in range(6)]
cover = {}
for a, b in edges:
    cover.setdefault(frozenset((a, b)), 0)
    cover[frozenset((a, b))] += 1
folds = [k for k in range(6) if frozenset(edges[k - 1]) == frozenset(edges[k])]
deg = 0
for a, b in edges:
    deg += 1 if (b - a) % 3 == 1 else -1
print("Prop 8.1: target edges covered", sorted((tuple(sorted(e)), c) for e, c in cover.items()), "; folds at source vertices",
      ["v%d" % k for k in folds], "; oriented degree", deg)

# Prop 8.2
for p, q in ((6, 3), (8, 4), (9, 3), (10, 5), (12, 4)):
    Fp = [(i, e, f) for i in range(p) for e in (0, 1) for f in (0, 1)]
    sp = [lambda x: (x[0], 1 - x[1], x[2]),
          lambda x, p=p: ((x[0] - 1) % p, 1, x[2]) if x[1] == 0 else ((x[0] + 1) % p, 0, x[2]),
          lambda x: (x[0], x[1], 1 - x[2])]
    sq = [lambda x: (x[0], 1 - x[1], x[2]),
          lambda x, q=q: ((x[0] - 1) % q, 1, x[2]) if x[1] == 0 else ((x[0] + 1) % q, 0, x[2]),
          lambda x: (x[0], x[1], 1 - x[2])]
    red = lambda x: (x[0] % q, x[1], x[2])
    G = check_G(Fp, sp)
    equi = all(red(sp[k](x)) == sq[k](red(x)) for k in range(3) for x in Fp)
    # (S): i = 1: sigma_0-orbits in F_1 = F/<sigma_2> have two points; i = 2: each <sigma_0, sigma_1>-orbit of F is a 2p-cycle (circle)
    F1 = orbits(Fp, [sp[2]])
    cls = {x: O for O in F1 for x in O}
    s0_on_F1 = all(cls[sp[0](x)] != cls[x] for x in Fp)
    top = orbits(Fp, [sp[0], sp[1]])
    topq = orbits([(i, e, f) for i in range(q) for e in (0, 1) for f in (0, 1)], [sq[0], sq[1]])
    # (R) for X_p at i = 2, j = 1: on each sigma_0-orbit of a top orbit O, the map O -> F_1 is a bijection onto its image orbit
    R = all(len({cls[y] for y in orbits(list(O), [sp[0]])[k]}) == 2 for O in top for k in range(len(orbits(list(O), [sp[0]]))))
    print("Prop 8.2 p=%d q=%d: G_2 relations %s, reduction equivariant %s, (S) at i=1 %s, top orbits %s -> target top orbits %s, (R) %s, "
          "bijective on a top orbit: %s" % (p, q, G, equi, s0_on_F1, sorted(len(O) for O in top), sorted(len(O) for O in topq), R,
                                            len({red(x) for x in top[0]}) == len(top[0])))
