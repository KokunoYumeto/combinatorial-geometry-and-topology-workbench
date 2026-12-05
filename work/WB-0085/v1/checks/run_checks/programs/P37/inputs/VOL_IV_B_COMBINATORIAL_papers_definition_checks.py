#!/usr/bin/env python3
"""Exact checks from definitions for the nets/bases audit.

Run in an empty directory containing this file:
    python VOL_IV_B_COMBINATORIAL_papers_definition_checks.py

Python 3.10+ and SymPy are required. No source attachment, network, or auxiliary
file is read. The JSON written to stdout is the complete deterministic result.
This is finite corroboration and falsification, not a proof of infinite cases.
"""
from collections import Counter, deque
from itertools import product, permutations, combinations
import json
from math import gcd
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form


def latin(table):
    n = len(table)
    goal = set(range(n))
    return all(set(row) == goal for row in table) and all(
        {table[i][j] for i in range(n)} == goal for j in range(n))


def divisions(table):
    n = len(table)
    left = [[None] * n for _ in range(n)]
    right = [[None] * n for _ in range(n)]
    for x, y in product(range(n), repeat=2):
        z = table[x][y]
        left[x][z] = y
        right[z][y] = x
    return left, right


def closure_witness(table):
    """Use the three coordinate bijections at each actual net point."""
    left, right = divisions(table)
    n = len(table)
    for a, b, x in product(range(n), repeat=3):
        c = table[a][b]
        f1 = lambda v: table[a][v]
        f2 = lambda v: right[v][b]
        f3 = lambda v: left[v][c]
        t = f3(f2(f1(x)))
        tt = f3(f2(f1(t)))
        if tt != x:
            return [a, b, x, t, tt]
    return None


def h_witness(table):
    """Classical H implication, enumerated as a six-variable relation."""
    n = len(table)
    for x1, x2, x3, y1, y2, y3 in product(range(n), repeat=6):
        if (table[x1][y2] == table[x2][y1] and
                table[x1][y3] == table[x2][y2] == table[x3][y1] and
                table[x2][y3] != table[x3][y2]):
            return [x1, x2, x3, y1, y2, y3]
    return None


def left_alt_witness(table):
    n = len(table)
    for x, z in product(range(n), repeat=2):
        l = table[table[x][x]][z]
        r = table[x][table[x][z]]
        if l != r:
            return [x, z, l, r]
    return None


def parastrophes(table):
    n = len(table)
    rel = [(x, y, table[x][y]) for x, y in product(range(n), repeat=2)]
    for p in permutations(range(3)):
        out = [[None] * n for _ in range(n)]
        for t in rel:
            out[t[p[0]]][t[p[1]]] = t[p[2]]
        assert latin(out)
        yield p, out


def net_checks():
    elements = list(product(range(4), range(2)))
    index = {x: i for i, x in enumerate(elements)}
    table = [[index[(u ^ v, e ^ f ^ int(u == 1 and v == 1))]
              for v, f in elements] for u, e in elements]
    assert latin(table)
    assert closure_witness(table) is None
    assert h_witness(table) is None
    witnesses = []
    for p, par in parastrophes(table):
        ld, rd = divisions(par)
        for a, b in product(range(8), repeat=2):
            iso = [[par[rd[x][b]][ld[a][y]] for y in range(8)]
                   for x in range(8)]
            identity = par[a][b]
            assert all(iso[identity][x] == x == iso[x][identity] for x in range(8))
            il, ir = divisions(iso)
            assert all(il[x][identity] == ir[identity][x] for x in range(8))
            w = left_alt_witness(iso)
            assert w is not None
            witnesses.append([list(p), a, b, w])
    positive = [[x ^ y for y in range(8)] for x in range(8)]
    assert closure_witness(positive) is None
    assert left_alt_witness(positive) is None
    # False broadening of the central-extension lemma: quotient C3 instead of C2^d.
    es = list(product(range(3), range(2)))
    ix = {x: i for i, x in enumerate(es)}
    bad = [[ix[((u + v) % 3, e ^ f ^ int(u == 1 and v == 1))]
            for v, f in es] for u, e in es]
    assert latin(bad)
    bad_closure, bad_h = closure_witness(bad), h_witness(bad)
    assert bad_closure is not None and bad_h is not None
    return {"loop_order": 8, "closure_point_input_cases": 512,
            "classical_H_six_variable_cases": 8**6,
            "parastrophe_principal_isotopes": len(witnesses),
            "all_have_coincident_inverses": True,
            "all_fail_left_alternativity": True,
            "first_failure": witnesses[0],
            "positive_control_C2_cubed_is_alternative": True,
            "false_control_C3_central_extension_closure_failure": bad_closure,
            "false_control_C3_central_extension_H_failure": bad_h}


def reduced_latin(n):
    rows = [tuple(range(n))]
    choices = list(permutations(range(n)))

    def rec():
        i = len(rows)
        if i == n:
            yield [list(r) for r in rows]
            return
        for row in choices:
            if row[0] == i and all(row[j] not in {r[j] for r in rows}
                                   for j in range(n)):
                rows.append(row)
                yield from rec()
                rows.pop()
    yield from rec()


def gf2_solve(equations, nvars):
    """Rows are (bit mask, right hand side); return a solution and nullity."""
    pivots = {}
    for mask, rhs in equations:
        while mask:
            p = mask.bit_length() - 1
            if p not in pivots:
                pivots[p] = (mask, rhs)
                break
            m, b = pivots[p]
            mask ^= m
            rhs ^= b
        if mask == 0 and rhs:
            return None
    solution = 0
    for p in sorted(pivots):
        m, b = pivots[p]
        if ((m & solution).bit_count() & 1) != b:
            solution |= 1 << p
    assert all(((m & solution).bit_count() & 1) == b for m, b in equations)
    return solution, nvars - len(pivots)


def sign_factor(table):
    n = len(table)
    # Variables are actual cross-fibre matching choices, not matrix products.
    aid = lambda i, j: i * n + j
    bid = lambda j, k: n * n + j * n + k
    cid = lambda k, i: 2 * n * n + k * n + i
    eqs = []
    for i, j, k in product(range(n), repeat=3):
        mask = (1 << aid(i, j)) | (1 << bid(j, k)) | (1 << cid(k, i))
        eqs.append((mask, int(table[i][j] != k)))
    answer = gf2_solve(eqs, 3 * n * n)
    if answer is None:
        return None
    sol, dim = answer
    return ([[sol >> aid(i, j) & 1 for j in range(n)] for i in range(n)],
            [[sol >> bid(j, k) & 1 for k in range(n)] for j in range(n)],
            [[sol >> cid(k, i) & 1 for i in range(n)] for k in range(n)], dim)


def lift_graph(table, signs):
    n = len(table)
    A, B, C = signs[:3]
    # Actual vertices, edges, and triangles; no spectral or matrix criterion.
    vertices = [("base", i) for i in range(3)] + [
        (i, x, s) for i, x, s in product(range(3), range(n), range(2))]
    vix = {v: i for i, v in enumerate(vertices)}
    adjacency = [set() for _ in vertices]

    def edge(a, b):
        i, j = vix[a], vix[b]
        adjacency[i].add(j)
        adjacency[j].add(i)
    for i, j in combinations(range(3), 2):
        edge(("base", i), ("base", j))
    for i, x in product(range(3), range(n)):
        edge((i, x, 0), (i, x, 1))
        for s in range(2):
            edge(("base", i), (i, x, s))
    for i, j, s in product(range(n), range(n), range(2)):
        edge((0, i, s), (1, j, s ^ A[i][j]))
        edge((1, i, s), (2, j, s ^ B[i][j]))
        edge((2, i, s), (0, j, s ^ C[i][j]))
    triangles = [t for t in combinations(range(len(vertices)), 3)
                 if all(y in adjacency[x] for x, y in combinations(t, 2))]
    edges = [(i, j) for i in range(len(vertices)) for j in adjacency[i] if i < j]
    g1_bad = next(([i, j, len(adjacency[i] & adjacency[j])]
                   for i, j in edges if len(adjacency[i] & adjacency[j]) != 1), None)
    g2_bad = next(([v, list(t), sum(w in adjacency[v] for w in t)]
                   for t in triangles for v in range(len(vertices)) if v not in t
                   and sum(w in adjacency[v] for w in t) != 1), None)
    return {"vertices": len(vertices), "edges": len(edges), "triangles": len(triangles),
            "G1_failure": g1_bad, "G2_failure": g2_bad}


def lift_checks():
    result = []
    for n in range(1, 6):
        tables = list(reduced_latin(n))
        admitted = []
        for tab in tables:
            fac = sign_factor(tab)
            if fac is not None:
                graph = lift_graph(tab, fac)
                assert graph["G1_failure"] is None and graph["G2_failure"] is None
                assert fac[3] == 3 * n - 1
                admitted.append({"table": tab, "switch_dimension": fac[3], "graph": graph})
        assert len(admitted) == (1 if n in (1, 2, 4) else 0)
        result.append({"order": n, "reduced_Latin_tables": len(tables), "admitted": admitted})
    tab = [[0, 1], [1, 0]]
    zero = [[0, 0], [0, 0]]
    bad = lift_graph(tab, (zero, zero, zero))
    assert bad["G1_failure"] is not None
    return {"orders": result,
            "false_control_all_plus_compatible_double_lift": bad}


class ResidueRing:
    def __init__(self, n):
        self.n, self.name, self.elements = n, f"Z/{n}", list(range(n))
        self.zero, self.one = 0, 1
    def add(self, a, b): return (a + b) % self.n
    def neg(self, a): return -a % self.n
    def mul(self, a, b): return (a * b) % self.n
    def unit(self, a): return gcd(a, self.n) == 1


class BinaryRing:
    def __init__(self, kind):
        self.kind, self.elements, self.zero, self.one = kind, list(range(4)), 0, 1
        self.name = {"field": "F4", "dual": "F2[eps]/eps²", "product": "F2xF2"}[kind]
        if kind == "product": self.one = 3
    def add(self, a, b): return a ^ b
    def neg(self, a): return a
    def mul(self, a, b):
        if self.kind == "product": return a & b
        out = 0
        for i, j in product(range(2), repeat=2):
            if (a >> i & 1) and (b >> j & 1): out ^= 1 << (i + j)
        if out & 4: out ^= (7 if self.kind == "field" else 4)
        return out
    def unit(self, a): return any(self.mul(a, b) == self.one for b in self.elements)


def ring_data(R):
    addv = lambda a, b: (R.add(a[0], b[0]), R.add(a[1], b[1]))
    negv = lambda a: (R.neg(a[0]), R.neg(a[1]))
    det = lambda a, b: R.add(R.mul(a[0], b[1]), R.neg(R.mul(a[1], b[0])))
    vertices = [a for a in product(R.elements, repeat=2)
                if any(R.add(R.mul(a[0], x), R.mul(a[1], y)) == R.one
                       for x, y in product(R.elements, repeat=2))]
    idx = {a: i for i, a in enumerate(vertices)}
    edges = [(i, j) for i, j in combinations(range(len(vertices)), 2)
             if R.unit(det(vertices[i], vertices[j]))]
    adjacency = [set() for _ in vertices]
    for i, j in edges: adjacency[i].add(j); adjacency[j].add(i)
    components, seen = [], set()
    for i in range(len(vertices)):
        if i in seen: continue
        todo, component = [i], set()
        while todo:
            v = todo.pop()
            if v in component: continue
            component.add(v)
            todo.extend(adjacency[v] - component)
        seen |= component
        components.append(component)
    rows = set()
    for a in vertices:
        row = [0] * len(vertices)
        row[idx[a]] += 1
        row[idx[negv(a)]] += 1
        rows.add(tuple(row))
    triangles = set()
    for i, j in edges:
        a, b = vertices[i], vertices[j]
        row = [0] * len(vertices)
        row[idx[addv(a, b)]] += 1
        row[i] -= 1
        row[j] -= 1
        rows.add(tuple(row))
        triangles.add(frozenset((i, j, idx[negv(addv(a, b))])))
    S = smith_normal_form(Matrix(sorted(rows)), domain=ZZ)
    diagonal = [abs(int(S[i, i])) for i in range(min(S.shape))]
    nonzero = [x for x in diagonal if x]
    invariants = [x for x in nonzero if x > 1]
    free = len(vertices) - len(nonzero)
    span = {R.zero}
    units = [u for u in R.elements if R.unit(u)]
    while True:
        new = span | {R.add(a, u) for a in span for u in units}
        if new == span: break
        span = new
    return vertices, triangles, components, invariants, free, len(span)


def finite_ring_checks():
    result = []
    for R in [ResidueRing(n) for n in range(2, 9)] + [BinaryRing("field"), BinaryRing("dual"), BinaryRing("product")]:
        vs, triangles, cs, inv, free, unitspan = ring_data(R)
        target = [R.n, R.n] if isinstance(R, ResidueRing) else [2, 2, 2, 2]
        assert inv == target and free == 0 and len(cs) == 1
        entry = {"ring": R.name, "primitive_vectors": len(vs), "basis_triangles": len(triangles),
                 "components": len(cs), "additive_unit_span_size": unitspan,
                 "ring_size": len(R.elements), "presentation_invariant_factors": inv,
                 "presentation_free_rank": free}
        if isinstance(R, ResidueRing) and R.n in (2, 3):
            idx = {a: i for i, a in enumerate(vs)}
            units = [u for u in R.elements if R.unit(u)]
            unitmaps = [[idx[(R.mul(u, a[0]), R.mul(u, a[1]))] for a in vs] for u in units]
            count = 0
            for p in permutations(range(len(vs))):
                if not all(p[um[i]] == um[p[i]] for um in unitmaps for i in range(len(vs))):
                    continue
                if all(frozenset(p[i] for i in tri) in triangles for tri in triangles):
                    count += 1
            q = R.n
            assert count == (q*q - 1) * (q*q - q)
            entry["unit_equivariant_triangle_automorphisms"] = count
        result.append(entry)
    R = BinaryRing("product")
    vs, tris, cs, *_ = ring_data(R)
    idx = {a: i for i, a in enumerate(vs)}
    swap = lambda r: ((r & 1) << 1) | (r >> 1)
    p = [idx[(swap(a[0]), swap(a[1]))] for a in vs]
    e1, e2 = (R.one, R.zero), (R.zero, R.one)
    assert p[idx[e1]] == idx[e1] and p[idx[e2]] == idx[e2]
    assert any(p[i] != i for i in range(len(vs)))
    assert all(frozenset(p[i] for i in t) in tris for t in tris)
    assert len(cs) == 1
    return {"rings": result,
            "false_control_without_unit_generation": {
                "ring": R.name, "map": "swap the two coefficient-ring factors",
                "basis_graph_connected": True, "fixes_standard_basis": True,
                "preserves_triangles_and_units": True, "not_A_linear": True}}


def cross(p, q): return p[0] * q[1] - p[1] * q[0]


def winding(path):
    assert path[0] == path[-1]
    answer = 0
    for p, q in zip(path, path[1:]):
        assert p != (0, 0) and q != (0, 0)
        assert cross(p, q) != 0 or p[0]*q[0] + p[1]*q[1] > 0
        if p[1] <= 0 < q[1] and cross(p, q) > 0: answer += 1
        if q[1] <= 0 < p[1] and cross(p, q) < 0: answer -= 1
    return answer


def topology_controls():
    base = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    results = []
    for k in (-3, -2, -1, 1, 2, 3):
        loop = base * abs(k) + [base[0]]
        if k < 0: loop.reverse()
        J = [(-y, x) for x, y in loop]
        summed = [(x-y, y+x) for x, y in loop]
        v = [(x, 1) for x, y in loop]
        z = [(1, y) for x, y in loop]
        assert winding(loop) == winding(J) == winding(summed) == k
        assert winding(v) == winding(z) == 0
        # Pointwise identity on vertices extends exactly over every linear segment.
        assert all((x-vx-zx+1, y-vy-zy+1) == (0, 0)
                   for (x,y),(vx,vy),(zx,zy) in zip(loop,v,z))
        results.append({"winding": k, "basis_and_sum_windings": [k,k,k],
                        "auxiliary_windings": [0,0], "eta_additive_image_zero": True})
    a = base + [base[0]]
    b = [(3, 0)] * 5
    s = [(x+3, y) for x, y in a]
    assert [winding(a), winding(b), winding(s)] == [1, 0, 0]
    return {"piecewise_linear_exact_controls": results,
            "false_control_unrestricted_primitive_addition_windings": [1,0,0]}


def main():
    output = {"method": "exact enumeration from incidence/presentation definitions; no input files",
              "nets": net_checks(), "lifts": lift_checks(),
              "finite_rings": finite_ring_checks(), "topology": topology_controls()}
    print(json.dumps(output, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
