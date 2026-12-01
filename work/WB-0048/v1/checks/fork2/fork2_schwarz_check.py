# own check (Claude Opus 5.5 at effort max, fork 2, 30 Nov 2026): the order-256 group H, its two generating pairs, the orbits of the
# elementary operations (signed permutations; unit powers in all three peripheral bases), and the tetrahedral order.
import itertools, sys
from collections import deque
pos = [(i, j) for i in range(5) for j in range(i + 1, 5)]
def mat(a, b, c, d, e, f, g, h):
    M = [[1 if i == j else 0 for j in range(5)] for i in range(5)]
    M[0][1] = a; M[1][2] = a; M[2][3] = b; M[3][4] = b
    M[0][2] = c; M[0][3] = d; M[0][4] = e; M[1][3] = f; M[1][4] = g; M[2][4] = h
    return tuple(tuple(r) for r in M)
def mul(A, B):
    return tuple(tuple(sum(A[i][k] & B[k][j] for k in range(5)) & 1 for j in range(5)) for i in range(5))
H = [mat(*t) for t in itertools.product((0, 1), repeat=8)]
idx = {M: i for i, M in enumerate(H)}
assert len(idx) == 256
tab = [[idx[mul(A, B)] for B in H] for A in H]          # closed, so a group
one = idx[mat(0,0,0,0,0,0,0,0)]
inv = [next(j for j in range(256) if tab[i][j] == one) for i in range(256)]
def pw(x, n):
    r = one
    for _ in range(n): r = tab[r][x]
    return r
P = [[pw(x, n) for n in range(8)] for x in range(256)]
assert all(tab[P[x][7]][x] == one for x in range(256))                    # exponent divides 8
def gen(a, b):
    S = {one}; q = [one]
    while q:
        x = q.pop()
        for g in (a, b):
            y = tab[x][g]
            if y not in S: S.add(y); q.append(y)
    return len(S) == 256
def E(i, j):
    return (i - 1, j - 1)
def unit(*ents):
    M = [[1 if i == j else 0 for j in range(5)] for i in range(5)]
    for (i, j) in ents: M[i][j] = 1
    return idx[tuple(tuple(r) for r in M)]
X = unit(E(1, 2), E(2, 3)); Y0 = unit(E(3, 4), E(4, 5)); Y1 = unit(E(3, 4), E(4, 5), E(2, 5))
assert gen(X, Y0) and gen(X, Y1)
def com(a, b): return tab[tab[tab[a][b]][inv[a]]][inv[b]]
def iota(a, b):
    M = H[com(a, b)]
    assert M[1][3] == 1
    return (M[0][4] + M[0][3] * M[1][4]) % 2
print("iota of the two pairs:", iota(X, Y0), iota(X, Y1))
def moves(a, b):
    h = [a, b, inv[tab[a][b]]]                                            # h0 h1 h2 = 1
    out = []
    for s in itertools.permutations(range(3)):
        sg = 1
        for i in range(3):
            for j in range(i + 1, 3):
                if s[i] > s[j]: sg = -sg
        im = [h[s[i]] if sg == 1 else inv[h[s[i]]] for i in range(3)]
        assert tab[tab[im[0]][im[1]]][im[2]] == one
        out.append((im[0], im[1]))
    for u in (1, 3, 5, 7):
        for v in (1, 3, 5, 7):
            out.append((P[a][u], P[b][v]))                                 # basis h0,h1
            n1, n2 = P[h[1]][u], P[h[2]][v]                                # basis h1,h2: h0 = (h1 h2)^-1
            out.append((inv[tab[n1][n2]], n1))
            n2, n0 = P[h[2]][u], P[h[0]][v]                                # basis h2,h0: h1 = (h2 h0)^-1
            out.append((n0, inv[tab[n2][n0]]))
    return out
def orbit(p):
    S = {p}; q = deque([p])
    while q:
        x = q.popleft()
        for y in moves(*x):
            if y not in S: S.add(y); q.append(y)
    return S
O0, O1 = orbit((X, Y0)), orbit((X, Y1))
print("orbit sizes:", len(O0), len(O1), "| disjoint:", not (O0 & O1), "| iota constant:", {iota(*p) for p in O0}, {iota(*p) for p in O1})
conj = {(tab[tab[g][X]][inv[g]], tab[tab[g][Y1]][inv[g]]) for g in range(256)}
print("no conjugate of the second pair in the first orbit:", not (conj & O0))
allg = sum(1 for a in range(256) for b in range(256) if (H[a][0][1], H[a][2][3]) != (0, 0) and (H[a][0][1] * H[b][2][3] + H[a][2][3] * H[b][0][1]) % 2 == 1)
print("pairs with independent images in F_2^2:", allg, "(all generate:", all(gen(*p) for p in list(O0)[:50] + list(O1)[:50]), ")")
