#!/usr/bin/env python3
"""Original finite audit by GPT-6 Astra Pro, 2026-12-02.

No supplied enumeration program is imported or used. Integer arithmetic only.
This verifies the two six-line signatures, their full extension counts, the
explicit counterexamples, and the proposed saturated-contact certificate.
"""
from collections import Counter
from itertools import combinations
import json
from pathlib import Path
from fractions import Fraction
from math import factorial, gcd
import sys


def sign(x):
    return (x > 0) - (x < 0)


def determinant(a, b, c):
    return (a[0]*(b[1]*c[2]-b[2]*c[1])
            - a[1]*(b[0]*c[2]-b[2]*c[0])
            + a[2]*(b[0]*c[1]-b[1]*c[0]))


def alternating_table(points):
    n = len(points)
    return {(i, j, k): sign(determinant(points[i], points[j], points[k]))
            for i in range(n) for j in range(n) for k in range(n)}


def row_options(chi, n, i):
    """All nonloop extensions of the uniform rank-two contraction M/i."""
    rows = set()
    for j in range(n):
        if j == i:
            continue
        for orientation in (-1, 1):
            for new_sign in (-1, 0, 1):
                row = [orientation*chi[i, k, j] for k in range(n)]
                row[j] = new_sign
                rows.add(tuple(row))
    assert len(rows) == 4*(n-1)
    return sorted(rows)


def enumerate_extensions(chi, n):
    options = {i: row_options(chi, n, i) for i in range(n)}
    chosen = {}
    answer = []

    def visit(remaining):
        if not remaining:
            upper = tuple(chosen[a][b] for a, b in combinations(range(n), 2))
            if next(x for x in upper if x) == 1:
                answer.append(tuple(chosen[i] for i in range(n)))
            return
        i = min(remaining, key=lambda j: len(remaining[j]))
        for row in remaining[i]:
            reduced = {}
            for j, rows in remaining.items():
                if j == i:
                    continue
                allowed = [r for r in rows if r[i] == -row[j]]
                if not allowed:
                    break
                reduced[j] = allowed
            else:
                chosen[i] = row
                visit(reduced)
                del chosen[i]
    visit(options)
    return answer


def extended_chi(chi, q):
    n = len(q)
    def value(i, j, k):
        if len({i, j, k}) < 3:
            return 0
        if n not in (i, j, k):
            return chi[i, j, k]
        if k == n:
            return q[i][j]
        if i == n:
            return q[j][k]
        return -q[i][k]
    return value


def signed_exchange_check(chi, q):
    f = extended_chi(chi, q)
    bases = [b for b in combinations(range(len(q)+1), 3) if f(*b)]
    count = 0
    for x in bases:
        for distinguished in range(3):
            x0 = x[distinguished]
            x1, x2 = [x[j] for j in range(3) if j != distinguished]
            cx = f(x0, x1, x2)
            for y in bases:
                rhs = cx*f(*y)
                ok = False
                for j in range(3):
                    replaced = list(y)
                    replaced[j] = x0
                    if f(y[j], x1, x2)*f(*replaced) == rhs:
                        ok = True
                        break
                assert ok, (q, x, distinguished, y)
                count += 1
    return count


def perfect_matchings(labels):
    if not labels:
        yield ()
        return
    i = labels[0]
    for p in range(1, len(labels)):
        j = labels[p]
        for rest in perfect_matchings(labels[1:p]+labels[p+1:]):
            yield ((i, j),)+rest


def matching_certificate(chi, n, matching):
    mate = {}
    for i, j in matching:
        mate[i], mate[j] = j, i
    edge = {(i, j): chi[i, j, mate[i]]*chi[i, j, mate[j]]
            for i in range(n) for j in range(n)
            if i != j and mate[i] != j}
    eps = {0: 1}
    stack = [0]
    while stack:
        i = stack.pop()
        for j in range(n):
            if (i, j) not in edge:
                continue
            needed = eps[i]*edge[i, j]
            if j in eps:
                if eps[j] != needed:
                    return None
            else:
                eps[j] = needed
                stack.append(j)
    assert len(eps) == n
    q = tuple(tuple(0 if i == j or mate[i] == j
                    else eps[i]*chi[i, j, mate[i]] for j in range(n))
              for i in range(n))
    assert all(q[i][j] == -q[j][i] for i in range(n) for j in range(n))
    return q


def word_signs(word):
    n = len(word)//2
    where = {x: j for j, x in enumerate(word)}
    q = [[0]*n for _ in range(n)]
    for i, j in combinations(range(1, n+1), 2):
        arc = lambda x: 0 < (where[x]-where[i])%(2*n) < (where[-i]-where[i])%(2*n)
        if arc(j) != arc(-j):
            q[i-1][j-1] = 1 if arc(j) else -1
            q[j-1][i-1] = -q[i-1][j-1]
    return q


def main():
    output = {'attribution': 'GPT-6 Astra Pro; separate reasoning setting not exposed',
              'arithmetic': 'exact integer', 'examples': {}}
    inputs = {
        'A3': [(t, t*t, 1) for t in range(3)],
        'A4': [(t, t*t, 1) for t in range(4)],
        'A5': [(t, t*t, 1) for t in range(5)],
        'A6': [(t, t*t, 1) for t in range(6)],
        'B6': [(1,0,1),(2,0,1),(0,1,1),(0,3,1),(1,1,1),(4,4,1)],
    }
    all_extensions = {}
    for name, points in inputs.items():
        n = len(points)
        chi = alternating_table(points)
        assert all(chi[b] for b in combinations(range(n), 3))
        extensions = enumerate_extensions(chi, n)
        counts = Counter(sum(q[i][j] == 0 for i, j in combinations(range(n), 2))
                         for q in extensions)
        tests = sum(signed_exchange_check(chi, q) for q in extensions)
        f = [counts[j] for j in range(n//2+1)]
        value = sum((-1)**j*c for j, c in enumerate(f))
        derivative = sum(j*(-1)**(j-1)*f[j] for j in range(1, len(f)))
        assert value == 1-n and derivative == n*(n-1)
        for a,b in combinations(range(n),2):
            assert sum((-1)**(sum(q[i][j]==0 for i,j in combinations(range(n),2))-1)
                       for q in extensions if q[a][b]==0) == 2
        first = sum(j*c for j, c in enumerate(f))
        cells = [first+n*(n-1), 2*first+2*n*(n-1), sum(f)]
        assert cells[0]-cells[1]+cells[2] == 1-n-4*sum((j-1)//2*c for j,c in enumerate(f) if j>=3 and j%2)
        output['examples'][name] = {'points': points, 'c': f, 'full_exchange_tests': tests,
                                    'surface_cell_counts_from_formula': cells,
                                    'euler': cells[0]-cells[1]+cells[2]}
        all_extensions[name] = extensions
        if n == 6:
            admissible = []
            for matching in perfect_matchings(tuple(range(n))):
                q = matching_certificate(chi, n, matching)
                if q is not None:
                    signed_exchange_check(chi, q)
                    admissible.append([[i+1, j+1] for i,j in matching])
            assert len(admissible) == f[3]
            output['examples'][name]['admissible_perfect_matchings'] = admissible

    maximum_counts = {}
    for n in (4, 6, 8, 10, 12, 14):
        chi = alternating_table([(t, t*t, 1) for t in range(n)])
        accepted = []
        total = 0
        for matching in perfect_matchings(tuple(range(n))):
            total += 1
            q = matching_certificate(chi, n, matching)
            if q is not None:
                accepted.append([[i+1,j+1] for i,j in matching])
                signed_exchange_check(chi, q)
        maximum_counts[str(n)] = {'tested': total, 'accepted_count': len(accepted),
                                  'accepted': accepted}
    output['alternating_maximum_contacts'] = maximum_counts

    chi = alternating_table([(t,t*t,1) for t in range(6)])
    word = [1,2,-3,-4,-6,-5,-1,-2,3,4,6,5]
    q = word_signs(word)
    candidates = []
    for r, s in zip(word, word[1:]+word[:1]):
        i, j = abs(r)-1, abs(s)-1
        if all(len({chi[i,j,k]*q[i][j], sign(r)*q[i][k], sign(s)*q[j][k]}) == 1
               for k in range(6) if k not in (i,j)):
            candidates.append([r,s])
    f = extended_chi(chi,q)
    lam,a,b,c,e = 4,0,2,5,6
    obstruction = [f(lam,a,b)*f(lam,c,e), -f(lam,a,c)*f(lam,b,e),
                   f(lam,a,e)*f(lam,b,c)]
    assert candidates == [[2,-3],[-1,-2],[3,4]]
    assert obstruction == [-1,-1,-1]
    output['polygon_counterexample'] = {'word':word, 'candidate_arcs':candidates,
                                        'GP_obstruction':obstruction}

    chi = alternating_table([(t,t*t,1) for t in range(7)])
    q = [[0,0,1,1,1,1,1],[0,0,1,1,1,1,1],[-1,-1,0,1,1,-1,-1],
         [-1,-1,-1,0,0,-1,-1],[-1,-1,-1,0,0,-1,-1],
         [-1,-1,1,1,1,0,-1],[-1,-1,1,1,1,1,0]]
    r = [row[:] for row in q]
    r[2][5], r[5][2], r[2][6], r[6][2] = 1,-1,0,0
    u = [row[:] for row in q]
    u[2][5],u[5][2] = 0,0
    output['contact_counterexample'] = {}
    for name, v in [('q',q),('r',r),('u',u)]:
        count = signed_exchange_check(chi,v)
        zeros = [[i+1,j+1] for i,j in combinations(range(7),2) if v[i][j]==0]
        output['contact_counterexample'][name] = {'zeros':zeros,'full_exchange_tests':count}
    assert all(u[i][j] == 0 or u[i][j] == q[i][j] for i,j in combinations(range(7),2))
    assert q[0][2] == r[0][2] == 1 and q[2][5] == -r[2][5] == -1

    def cross(a,b):
        return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
    def projective(v):
        d = gcd(gcd(abs(v[0]),abs(v[1])),abs(v[2]))
        assert d
        v = tuple(x//d for x in v)
        return v if next(x for x in v if x)>0 else tuple(-x for x in v)
    points = inputs['B6']
    lines = [projective(cross(a,b)) for a,b in combinations(points,2)]
    vertices = {projective(cross(a,b)) for a,b in combinations(lines,2)}
    multiplicities = Counter(sum(sum(a*b for a,b in zip(v,l))==0 for l in lines) for v in vertices)
    assert dict(multiplicities) == {2:42,3:1,5:6}
    edges = sum(m*k for m,k in multiplicities.items())
    output['straight_B6'] = {'dual_lines':len(lines),'dual_vertices':len(vertices),
                            'multiplicities':dict(multiplicities),'dual_edges':edges,
                            'dual_faces':1-len(vertices)+edges}

    target = Path(__file__).with_name('VOL_IV_B_COMBINATORIAL_papers_relpos_independent_output.json')
    target.write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps({'output':str(target),'examples':{k:v['c'] for k,v in output['examples'].items()},
                      'max_contacts':{n:x['accepted_count'] for n,x in maximum_counts.items()}},indent=2))


def refinement_check():
    results = {}
    for n in range(3,11):
        chi = alternating_table([(i,i*i,1) for i in range(n)])
        ext = enumerate_extensions(chi,n)
        counts = Counter(sum(q[i][j]==0 for i,j in combinations(range(n),2)) for q in ext)
        no_last = Counter(sum(q[i][j]==0 for i,j in combinations(range(n),2))
                          for q in ext if all(q[i][n-1] for i in range(n-1)))
        formula = []
        for j in range(n//2+1):
            c = Fraction(n*factorial(n-j-2)*(n*n+3*n-6*j-4), factorial(j)*factorial(n-2*j))
            c *= Fraction(2)**(n-2*j-3)
            if j == 0:
                c -= n
            assert c.denominator == 1 and c == counts[j]
            assert n*no_last[j] == (n-2*j)*c
            formula.append(int(c))
        results[str(n)] = {'enumerated_c':formula,'no_contact_on_last_line':dict(no_last),
                            'counted_by':'independent rank-two row constraint enumeration'}
        print(n,formula,flush=True)
    target=Path(__file__).with_name('VOL_IV_B_COMBINATORIAL_papers_relpos_refinement_output.json')
    target.write_text(json.dumps({'attribution':'GPT-6 Astra Pro; separate reasoning setting not exposed',
                                 'results':results,'arithmetic':'exact integer/rational'},indent=2)+'\n')


if __name__ == '__main__':
    if '--refinement' in sys.argv:
        refinement_check()
    else:
        main()
