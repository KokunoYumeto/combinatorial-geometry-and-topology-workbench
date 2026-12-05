"""Own check program for IV.B, "The genus of Grothendieck's relative-position surface" (fork 2 = session 78d702d1, Claude Opus 5.5 at effort max,
30 Nov 2026). No code of the writing run is used. Standard library only.

For an arrangement of n projective lines (normal vectors in Z^3, not all concurrent, multiple points allowed):
1. all relative positions of one more pseudoline, by joining the rank-two patterns on every old line (Las Vergnas);
2. the numbers c_j, F(-1) = 1-n, F'(-1) = sum of multiplicities, and the identity at every old vertex;
3. the disk of every position: its signed boundary word (packets included), its resolution, specialization and exceptional intervals in cyclic order;
4. the gluing: partners, endpoint maps, all corner circuits (length four, four different faces), numbers of faces, edges, vertices, connectedness,
   orientability, the Euler characteristic 1 - n - 4 sum k c_(2k+1).
"""
import itertools
import sys
from functools import cmp_to_key

sgn = lambda x: (x > 0) - (x < 0)


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


class Arr:
    def __init__(self, A):
        self.A, self.n = A, len(A)
        n = self.n
        self.chi = lambda i, j, k: sgn(dot(cross(A[i], A[j]), A[k]))
        # old vertices: sets of lines
        self.V, self.vid, self.C = [], {}, []
        for i, j in itertools.combinations(range(n), 2):
            if (i, j) in self.vid:
                continue
            c = cross(A[i], A[j])
            F = [k for k in range(n) if dot(c, A[k]) == 0]
            v = len(self.V)
            self.V.append(tuple(F))
            self.C.append(c)
            for x, y in itertools.combinations(F, 2):
                self.vid[(x, y)] = v
        assert any(len(F) < n for F in self.V)
        # sign of the cocircuit a_x x a_y against the chosen C_v
        self.s = {}
        for (x, y), v in self.vid.items():
            c = cross(A[x], A[y])
            t = next(sgn(p) * sgn(q) for p, q in zip(c, self.C[v]) if q)
            self.s[(x, y)], self.s[(y, x)] = t, -t
        # cyclic order of the vertices on line i: (v, sign) list Y_1..Y_m so that the circle is Y_1..Y_m,-Y_1..-Y_m
        self.row = []
        for i in range(n):
            vs = [v for v in range(len(self.V)) if i in self.V[v]]
            # vectors C_v lie in the plane a_i^perp; order them by angle in an oriented basis of that plane
            a = A[i]
            e = next(self.C[v] for v in vs)
            f = cross(a, e)
            pts = []
            for v in vs:
                c = self.C[v]
                x, y = dot(c, e), dot(c, f)
                t = 1
                if y < 0 or (y == 0 and x < 0):
                    x, y, t = -x, -y, -1
                pts.append((x, y, v, t))
            pts.sort(key=cmp_to_key(lambda p, q: -sgn(p[0] * q[1] * 1 - p[1] * q[0] * 1)))
            # angles in a non-orthonormal but orthogonal basis (lengths do not change the order)
            self.row.append([(v, t) for (_, _, v, t) in pts])
        self.positions()

    def q(self, sig, i, j):
        if i == j:
            return 0
        v = self.vid[(min(i, j), max(i, j))]
        return self.s[(i, j)] * sig[v]

    def patterns(self, i):
        m = len(self.row[i])
        out = []
        for e in (1, -1):
            for k in range(m):
                # crossing at vertex k: signs e before, -e after, zero at k
                out.append([e if j < k else (0 if j == k else -e) for j in range(m)])
                # crossing in the edge after vertex k (k = m-1: no change)
                out.append([e if j <= k else -e for j in range(m)])
        return out

    def positions(self):
        n, nv = self.n, len(self.V)
        sols = [dict()]
        for i in range(n):
            new = []
            pats = [{v: t * x for (v, t), x in zip(self.row[i], p)} for p in self.patterns(i)]
            for s in sols:
                for p in pats:
                    if all(s.get(v, x) == x for v, x in p.items()):
                        d = dict(s)
                        d.update(p)
                        new.append(d)
            seen, sols = set(), []
            for d in new:
                key = tuple(sorted(d.items()))
                if key not in seen:
                    seen.add(key)
                    sols.append(d)
        self.all = set(tuple(d[v] for v in range(nv)) for d in sols)
        self.canon_set = set(self.canon(s) for s in self.all)

    def canon(self, s):
        f = next(x for x in s if x)
        return s if f > 0 else tuple(-x for x in s)

    def word(self, sig):
        """cyclic list of packets (lists of signed labels, label i+1), for the orientation given by sig"""
        n = self.n
        q = [[self.q(sig, i, j) for j in range(n)] for i in range(n)]
        # classes of lines parallel with respect to the new element
        cls, rest = [], set(range(n))
        while rest:
            i = min(rest)
            c = [j for j in rest if q[i][j] == 0]
            cls.append(sorted(c))
            rest -= set(c)
        assert len(cls) >= 2
        eps = {}
        for c in cls:
            r = c[0]
            k = next(x for x in range(n) if x not in c)
            for j in c:
                eps[j] = q[r][k] * q[j][k]     # eps_j j on the ray of +r
                assert all(q[r][x] * q[j][x] == eps[j] for x in range(n) if x not in c)
        # half circle from the packet of +cls[0][0]
        r0 = cls[0][0]
        reps = []
        for c in cls[1:]:
            r = c[0]
            reps.append((c, q[r0][r]))         # sign e with e*r in the positive open arc from +r0 to -r0
        def cmpc(x, y):
            (c, e), (d, f) = x, y
            return -(e * f * q[c[0]][d[0]])
        reps.sort(key=cmp_to_key(cmpc))
        order = [(cls[0], 1)] + reps
        packs = []
        for c, e in order:
            labs = [(e * eps[j], j) for j in c]
            k = next(x for x in range(n) if x not in c)
            def cmpp(x, y):
                (a, i), (b, j) = x, y
                t = -b * self.chi(i, j, k) * q[i][k]
                return -1 if t == 1 else 1
            labs.sort(key=cmp_to_key(cmpp))
            packs.append([a * (i + 1) for a, i in labs])
        opp = [[-x for x in reversed(p)] for p in packs]
        return packs + opp

    def flat(self, sig):
        return [x for p in self.word(sig) for x in p]

    def zeros(self, sig):
        return [v for v, x in enumerate(sig) if x == 0]

    def spec(self, sig):
        """ordinary immediate specializations: v with sig(v) != 0 and sig with v zero valid"""
        out = []
        for v, x in enumerate(sig):
            if x:
                t = sig[:v] + (0,) + sig[v + 1:]
                if t in self.all:
                    out.append((v, t))
        return out

    def resolve(self, sig, v, labels):
        """the resolution of sig at v which reverses the packet with the given label set; aligned orientation"""
        for x in (1, -1):
            t = sig[:v] + (x,) + sig[v + 1:]
            if t in self.all and self.reversed_at(sig, t, labels):
                return t
        raise AssertionError("no resolution")

    def reversed_at(self, sig, t, labels):
        w, u = self.flat(sig), self.flat(t)
        i = [k for k, x in enumerate(w) if x in labels]
        N = len(w)
        st = next(k for k in i if (k - 1) % N not in i)
        w = w[st:] + w[:st]
        m = len(labels)
        new = list(reversed(w[:m])) + w[m:]
        k = u.index(new[0])
        return u[k:] + u[:k] == new

    def crossing(self, sig, i):
        """('e', k) or ('v', v): where the new line crosses old line i"""
        s = [t * sig[v] for v, t in self.row[i]]
        for k, x in enumerate(s):
            if x == 0:
                return ("v", self.row[i][k][0])
        for k in range(len(s) - 1):
            if s[k] != s[k + 1]:
                return ("e", k)
        return ("e", len(s) - 1)

    def events(self, sig):
        """cyclic list of events (key, position) in the orientation of sig"""
        if sig in self.cache:
            return self.cache[sig]
        w = self.flat(sig)
        N = len(w)
        pos = {x: k for k, x in enumerate(w)}
        ev = []
        for p in self.word(sig):
            if len(p) > 1:
                v = self.vid[tuple(sorted(abs(x) - 1 for x in p[:2]))]
                assert sig[v] == 0 and set(abs(x) - 1 for x in p) == set(self.V[v])
                ev.append((("G", v, frozenset(p)), pos[p[0]], pos[p[0]] + len(p) - 1))
        for v, t in self.spec(sig):
            packs = [p for p in self.word(t) if set(abs(x) - 1 for x in p) == set(self.V[v])]
            good = [p for p in packs if self.reversed_at(t, sig, frozenset(p))]
            assert len(packs) == 2 and len(good) == 1
            lab = frozenset(good[0])
            ks = sorted(pos[x] for x in lab)
            # contiguous modulo N
            st = next(k for k in ks if (k - 1) % N not in ks)
            assert sorted((st + j) % N for j in range(len(ks))) == ks
            ev.append((("S", v, lab), st, st + len(ks) - 1))
        Z = self.zeros(sig)
        for i in range(self.n):
            if len(Z) > 1 or (len(Z) == 1 and i not in self.V[Z[0]]):
                continue
            sides = set(sig[v] * sgn(dot(self.C[v], self.A[i])) for v in range(len(self.V)) if i not in self.V[v])
            if len(sides) != 1 or 0 in sides:
                continue
            r = sides.pop()
            # old vertices on the side r of line i; the empty corridor faces the other side
            a, b = (i + 1, -(i + 1)) if r == 1 else (-(i + 1), i + 1)
            lo, hi = pos[a], pos[b]
            if hi < lo:
                hi += N
            if not Z:
                # the fan that starts at the endpoint a inside the arc
                best = [e for e in ev if e[0][0] == "S" and a in e[0][2] and all(((pos[x] - lo) % N) <= hi - lo for x in e[0][2])]
                if len(best) != 1:
                    raise AssertionError(("exceptional fan", best))
                c = (pos[a] + len(best[0][0][2]) - 1) + 0.5
            else:
                # extreme member facing the arc: the arc from a to b contains no member of the packet
                mem = [x for x in self.V[Z[0]] if x != i]
                if any(0 < (pos[y] - lo) % N < hi - lo for x in mem for y in (x + 1, -x - 1)):
                    continue
                c = lo + 0.5
            ev.append((("E", i), c, c))
        ev = [(k, s % N, ((s + e) / 2.0) % N) for k, s, e in ev]
        ev.sort(key=lambda x: x[2])
        out = [k for k, _, _ in ev]
        assert len(set(out)) == len(out)
        self.cache[sig] = out
        return out

    def cross_event(self, sig, key):
        """partner face (aligned orientation for ordinary events) and partner event"""
        if key[0] == "G":
            t = self.resolve(sig, key[1], key[2])
            return t, ("S", key[1], key[2])
        if key[0] == "S":
            t = sig[:key[1]] + (0,) + sig[key[1] + 1:]
            return t, ("G", key[1], key[2])
        i = key[1]
        on = set(v for v, _ in self.row[i])
        t = tuple(-x if v in on else x for v, x in enumerate(sig))
        return t, key

    def endname(self, sig, i, nb):
        """name of the end of the exceptional interval E_i of sig next to the event nb"""
        if nb[0] == "S":
            return ("v", nb[1])
        assert nb[0] == "G"
        t = self.resolve(sig, nb[1], nb[2])
        return self.crossing(t, i)

    def glue(self):
        self.cache = {}
        faces = sorted(self.canon_set)
        nE, corners = 0, set()
        for f in faces:
            ev = self.events(f)
            assert len(ev) >= 3, (f, ev)
            nE += len(ev)
            for k in range(len(ev)):
                corners.add((f, ev[k], ev[(k + 1) % len(ev)]))
        assert nE % 2 == 0

        def step(f, L, R, which):
            """cross the event R (which = 'R') or L from the corner (L, R) of the canonical face f; returns the corner in the partner face and the side"""
            key = R if which == "R" else L
            t, k2 = self.cross_event(f, key)
            c = self.canon(t)
            ev = self.events(c)
            p = ev.index(k2)
            if key[0] != "E":
                # aligned orientation t; canonical orientation is t or -t
                left = (which == "R")          # the corner is at the left end of R / right end of L, in the orientation f
                if c != t:
                    left = not left
                return (c, ev[p - 1], k2, "L") if left else (c, k2, ev[(p + 1) % len(ev)], "R")
            nb = L if which == "R" else R
            nm = self.endname(f, key[1], nb)
            a, b = ev[p - 1], ev[(p + 1) % len(ev)]
            na, nb2 = self.endname(c, key[1], a), self.endname(c, key[1], b)
            assert na != nb2
            if na == nm:
                return (c, a, k2, "L")
            assert nb2 == nm, (nm, na, nb2)
            return (c, k2, b, "R")
        seen, orbits, gg = set(), 0, 0
        for cor in corners:
            f, L, R = cor
            if L[0] == "G" and R[0] == "G":
                assert L[1] != R[1]
                gg += 1
            if cor in seen:
                continue
            orb, cur, side = [cor], cor, "R"
            while True:
                c, a, b, other = step(cur[0], cur[1], cur[2], side)
                nxt = (c, a, b)
                assert nxt in corners, nxt
                if nxt == cor:
                    break
                orb.append(nxt)
                cur, side = nxt, other
                assert len(orb) <= 8, orb
            assert len(orb) == 4 and len(set(x[0] for x in orb)) == 4, orb
            assert len(set(orb)) == 4 and not (set(orb) & seen)
            seen |= set(orb)
            orbits += 1
        # partners: involution without fixed points; connectedness; orientability
        adj = {}
        for f in faces:
            for k in self.events(f):
                t, k2 = self.cross_event(f, k)
                c = self.canon(t)
                assert c != f and k2 in self.events(c)
                t3, k3 = self.cross_event(c, k2)
                assert self.canon(t3) == f and k3 == k
                if k[0] != "E":
                    rel = -1 if c == t else 1
                else:
                    ev, e2 = self.events(f), self.events(c)
                    p, p2 = ev.index(k), e2.index(k2)
                    same = self.endname(f, k[1], ev[p - 1]) == self.endname(c, k[1], e2[p2 - 1])
                    rel = -1 if same else 1
                adj.setdefault(f, []).append((c, rel))
        o, st, ori = {faces[0]: 1}, [faces[0]], True
        while st:
            x = st.pop()
            for y, r in adj[x]:
                if y not in o:
                    o[y] = o[x] * r
                    st.append(y)
                elif o[y] != o[x] * r:
                    ori = False
        assert len(o) == len(faces)
        return len(faces), nE // 2, orbits, gg, ori


def run(name, A, glue=True):
    X = Arr(A)
    n = X.n
    c = {}
    for s in X.canon_set:
        c[len(X.zeros(s))] = c.get(len(X.zeros(s)), 0) + 1
    F1 = sum(c.values())
    Fm = sum(v * (-1) ** k for k, v in c.items())
    dF = sum(k * v for k, v in c.items())
    dm = sum(k * v * (-1) ** (k - 1) for k, v in c.items())
    b = sum(len(f) for f in X.V)
    assert Fm == 1 - n and dm == b, (name, Fm, dm, b)
    for v in range(len(X.V)):
        assert sum((-1) ** (len(X.zeros(s)) - 1) for s in X.canon_set if s[v] == 0) == len(X.V[v])
    chi = 1 - n - 4 * sum((k // 2) * v for k, v in c.items() if k % 2 == 1 and k > 1)
    res = ""
    if glue:
        f2, f1, f0, gg, ori = X.glue()
        assert (f2, f1, f0) == (F1, 2 * dF + 2 * b, dF + b), (name, f2, f1, f0)
        assert gg == dF - b and f0 == gg + 2 * b
        assert f0 - f1 + f2 == chi and not ori
        res = "; gluing: f = (%d, %d, %d), all corner circuits of length four, connected, nonorientable, chi = %d" % (f0, f1, f2, chi)
    print("%-34s n = %d, c = %s, F(-1) = %d, F'(-1) = %d%s" % (name, n, [c.get(k, 0) for k in range(max(c) + 1)], Fm, dm, res))
    return c


def chirotope_ok(chi, N):
    """unsigned basis exchange and the three-term condition for a rank-three alternating sign map on range(N)"""
    B = [frozenset(x) for x in itertools.combinations(range(N), 3) if chi(*x)]
    S = set(B)
    for X in B:
        for Y in B:
            for b in X - Y:
                if not any((X - {b}) | {c} in S for c in Y - X):
                    return False
    for five in itertools.combinations(range(N), 5):
        for l in five:
            a, b, c, e = [x for x in five if x != l]
            s = [chi(l, a, b) * chi(l, c, e), -chi(l, a, c) * chi(l, b, e), chi(l, a, e) * chi(l, b, c)]
            if not ((1 in s and -1 in s) or s == [0, 0, 0]):
                return False
    return True


def extended(n, q):
    """moment-curve chirotope on 0..n-1 and the new element n with chi(i, j, n) = q[i][j]"""
    def chi(i, j, k):
        if len({i, j, k}) < 3:
            return 0
        x, s = [i, j, k], 1
        for a in range(3):
            for b in range(2 - a):
                if x[b] > x[b + 1]:
                    x[b], x[b + 1], s = x[b + 1], x[b], -s
        return s * (q[x[0]][x[1]] if x[2] == n else 1)
    return chi


def check_extra():
    q = [[0, 0, 1, 1, 1, 1, 1], [0, 0, 1, 1, 1, 1, 1], [-1, -1, 0, 1, 1, -1, -1], [-1, -1, -1, 0, 0, -1, -1],
         [-1, -1, -1, 0, 0, -1, -1], [-1, -1, 1, 1, 1, 0, -1], [-1, -1, 1, 1, 1, 1, 0]]
    r = [x[:] for x in q]
    r[2][5], r[5][2], r[2][6], r[6][2] = 1, -1, 0, 0
    u = [x[:] for x in q]
    u[2][5] = u[5][2] = 0
    Z = lambda m: sorted((i + 1, j + 1) for i in range(7) for j in range(i + 1, 7) if m[i][j] == 0)
    assert Z(q) == [(1, 2), (4, 5)] and Z(r) == [(1, 2), (3, 7), (4, 5)] and Z(u) == [(1, 2), (3, 6), (4, 5)]
    assert all(chirotope_ok(extended(7, m), 8) and all(any(x) for x in m) for m in (q, r, u))
    le = lambda a, b: all(x in (0, y) for x, y in zip(sum(a, []), sum(b, [])))
    neg = lambda m: [[-x for x in y] for y in m]
    assert le(u, q) and u != q and not le(r, q) and not le(neg(r), q)
    # the six-line word that passes the local tests
    W = (1, 2, -3, -4, -6, -5, -1, -2, 3, 4, 6, 5)
    pos = {x: k for k, x in enumerate(W)}
    def qw(i, j):
        a, b = pos[i], pos[-i]
        L = (b - a) % 12
        return 1 if 0 < (pos[j] - a) % 12 < L else -1
    Q = [[0 if i == j else qw(i + 1, j + 1) for j in range(6)] for i in range(6)]
    assert all(Q[i][j] == -Q[j][i] for i in range(6) for j in range(6))
    assert [[Q[i][j] for j in range(i + 1, 6)] for i in range(5)] == [[1, -1, -1, -1, -1], [-1, -1, -1, -1], [1, 1, 1], [1, 1], [-1]]
    assert not chirotope_ok(extended(6, Q), 7)
    chi = extended(6, Q)
    assert (chi(4, 0, 2) * chi(4, 5, 6), -chi(4, 0, 5) * chi(4, 2, 6), chi(4, 0, 6) * chi(4, 2, 5)) == (-1, -1, -1)
    # candidate empty triangles
    cand = []
    for k in range(12):
        x, y = W[k], W[(k + 1) % 12]
        i, j, e, f = abs(x) - 1, abs(y) - 1, sgn(x), sgn(y)
        if all(chi(i, j, l) * Q[i][j] == e * Q[i][l] == f * Q[j][l] for l in range(6) if l not in (i, j)):
            cand.append((x, y))
    assert sorted(cand) == sorted([(2, -3), (-1, -2), (3, 4)])
    print("seven-line contact example: three extensions, u < q, r not below q; the six-line word: three candidate triangles, no chirotope")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    mom = lambda n: [(t, t * t, 1) for t in range(n)]
    c = run("three lines", mom(3))
    assert c == {0: 4, 1: 6}
    run("four generic lines", mom(4))
    run("triple point and a line", [(1, 0, 0), (0, 1, 0), (1, 1, 0), (0, 0, 1)])
    run("five generic lines", mom(5))
    run("near-pencil of five", [(1, 0, 0), (0, 1, 0), (1, 1, 0), (1, -1, 0), (1, 2, 1)])
    run("two triple points", [(1, 0, 0), (0, 1, 0), (1, 1, 0), (1, 0, 1), (0, 1, 1)])
    run("complete quadrilateral (A_3)", [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, -1, 0), (0, 1, -1), (1, 0, -1)])
    run("six lines with one triple point", [(1, 0, 0), (0, 1, 0), (1, 1, 0), (1, 2, 1), (2, 1, 3), (3, -1, 2)])
    A = run("six lines A (moment curve)", mom(6))
    assert [A.get(k, 0) for k in range(4)] == [74, 132, 57, 4]
    B = run("six lines B", [(1, 0, 1), (2, 0, 1), (0, 1, 1), (0, 3, 1), (1, 1, 1), (4, 4, 1)])
    assert [B.get(k, 0) for k in range(4)] == [80, 150, 75, 10]
    check_extra()
    print("all checks pass")
