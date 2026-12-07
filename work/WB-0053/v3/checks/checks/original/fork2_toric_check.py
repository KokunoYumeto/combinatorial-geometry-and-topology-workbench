# own check (Claude Opus 5.5 at effort max, fork 2, 30 Nov 2026) of the cubic plumbing coefficient: the matching
# Z1(h1(zeta)) = Z2(h2(t/zeta)) solved order by order in t, with symbolic cubic, quartic and quintic germ coefficients.
import sympy as sp
b1, b2, c1, c2, d1, d2 = sp.symbols("b1 b2 c1 c2 d1 d2")
a = sp.Rational(1, 2)
ORD, M = 3, 8          # order in t; number of positive Laurent coefficients kept
def inverse(co, N):    # h with g(h(x)) = x, g = x + co2 x^2 + ...
    x = sp.symbols("x"); h = [0, 1] + [0] * (N - 1)
    for n in range(2, N + 1):
        s = sp.symbols("s"); h[n] = s
        H = sum(h[i] * x ** i for i in range(1, n + 1))
        tot = sum(co.get(k, 0) * H ** k for k in range(1, n + 1))
        coef = sp.expand(tot).coeff(x, n)
        h[n] = sp.simplify(sp.solve(coef, s)[0])
    return h
N = 6
h1 = inverse({1: 1, 2: a, 3: b1, 4: c1, 5: d1}, N); h2 = inverse({1: 1, 2: a, 3: b2, 4: c2, 5: d2}, N)
def powser(h, m, N):   # coefficients c_i of h(x)^{-m} = x^{-m} * sum c_i x^i
    x = sp.symbols("x")
    f = sum(h[i + 1] * x ** i for i in range(N))
    s = sp.series(f ** (-m), x, 0, N).removeO()
    return [sp.expand(s).coeff(x, i) for i in range(N)]
P1 = {m: powser(h1, m, N) for m in range(1, ORD + 1)}; P2 = {m: powser(h2, m, N) for m in range(1, M + 1)}
A = {}; B = {}
# order n: sum_{m>=1} sum_i B[m, n-i+m] c2[m][i] zeta^{m-i}  (t-power j + i - m = n, j = n - i + m >= m, i <= n)
#        = delta_{n0} h1(zeta) + A[0,n] + sum_{m=1}^{n-1} A[m,n] sum_i c1[m][i] zeta^{i-m}
for n in range(ORD + 1):
    for p in range(M, 0, -1):                               # positive powers give B[p, n+p]
        if p > N - 1 and n == 0: B[p, p] = 0; continue
        lhs = h1[p] if n == 0 and p <= N else 0
        for m in range(1, n):
            i = p + m
            if i < N: lhs += A[m, n] * P1[m][i] if (m, n) in A else 0
        rhs = sum(B.get((p + i, n - i + p + i), 0) * P2[p + i][i] for i in range(1, n + 1) if p + i <= M)
        B[p, n + p] = sp.expand(lhs - rhs)
    for q in range(1, n):                                   # negative powers zeta^{-q} give A[q, n]
        pass
    # unknown A[m,n] (m = n-1..1) enter positive powers too: solve consistently by iteration
    for it in range(3):
        for q in range(n - 1, 0, -1):
            rhs = sum(B.get((i - q, n - i + i - q), 0) * P2[i - q][i] for i in range(q + 1, n + 1) if 1 <= i - q <= M)
            lhs_other = sum(A[m, n] * P1[m][m - q] for m in range(q + 1, n) if (m, n) in A)
            A[q, n] = sp.expand(rhs - lhs_other)
        for p in range(M, 0, -1):
            lhs = (h1[p] if n == 0 and p <= N else 0) + sum(A[m, n] * P1[m][p + m] for m in range(1, n) if (m, n) in A and p + m < N)
            rhs = sum(B.get((p + i, n - i + p + i), 0) * P2[p + i][i] for i in range(1, n + 1) if p + i <= M)
            B[p, n + p] = sp.expand(lhs - rhs)
    rhs0 = sum(B.get((i, n), 0) * P2[i][i] for i in range(1, n + 1) if i <= M and i < N)
    A[0, n] = sp.expand(rhs0 - sum(A[m, n] * P1[m][m] for m in range(1, n) if (m, n) in A)) if n >= 1 else 0
t = sp.symbols("t")
Z2 = sum(B.get((m, j), 0) * t ** j for m in range(1, ORD + 1) for j in range(m, ORD + 1))
Z1 = 1 + sum(A.get((m, j), 0) * t ** j for m in range(0, ORD) for j in range(1, ORD + 1))
L = sp.series(sp.expand(Z2) / sp.expand(Z1), t, 0, 4).removeO()
for k in range(1, 4):
    print("t^%d:" % k, sp.factor(sp.expand(L).coeff(t, k)))
print("difference from the paper's cubic coefficient:", sp.simplify(sp.expand(L).coeff(t, 3) - (sp.Rational(9, 16) - sp.Rational(5, 4) * (b1 + b2) + 4 * b1 * b2)))
l1, l2 = sp.symbols("l1 l2", positive=True)
be = lambda l: sp.Rational(5, 16) + 1 / (16 * (l ** 2 + 4))
print("cap coefficient:", sp.simplify((sp.Rational(9, 16) - sp.Rational(5, 4) * (be(l1) + be(l2)) + 4 * be(l1) * be(l2)) - (sp.Rational(11, 64) + 1 / (64 * (l1 ** 2 + 4) * (l2 ** 2 + 4)))))
