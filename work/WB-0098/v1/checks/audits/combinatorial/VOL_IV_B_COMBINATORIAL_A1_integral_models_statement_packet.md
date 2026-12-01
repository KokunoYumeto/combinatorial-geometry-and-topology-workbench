# Statement-only packet: nine integral affine models

Prepared 2026-11-30 by GPT-6 Astra (OpenAI; reasoning effort not exposed by runtime). The preparer has read the candidate proof, but this packet supplies only definitions and statements. Exact target scopes: the finite-model clause of `E:RESEARCH_SA04:A1-tests` and the incidence/group clause of `E:RESEARCH_SA04:A1-golden`. The other discriminant and infinite-model clauses are not included in this independent check request. Disclose prior exposure to K70/K72/K83 or other equivalent proof notes. Keep SA04 A1.tex and its programs unopened until freeze.

Let O=Z[t]/(t²+t−1), and write t′=−1−t. For parameters a,b in a coefficient ring A define affine transformations of A³ by

\[
s_0(x,y,z)=(1-x+ay+az,y,z),\quad
s_1(x,y,z)=(y-(1+b)z,x+(1+b)z,z),\quad
s_2(x,y,z)=(x,z,y).
\]

Let G be the generated affine transformation group. Take the G-orbit of 0 as selected vertices, the G-orbit of the x-axis as selected lines, and the G-orbit of z=0 as selected planes. Incidence means literal containment of their relative affine subspaces, and the base flag is 0⊂{y=z=0}⊂{z=0}. For a nonzero A-algebra R, use the images of these selected objects in R³.

The nine cases and claimed counts are:

| Case | A | (a,b) | vertices | lines | planes | group and full flags |
|---|---|---|---:|---:|---:|---:|
| tetrahedral | Z | (−1,−1) | 4 | 6 | 4 | 24 |
| cubic | Z | (0,−1) | 8 | 12 | 6 | 48 |
| octahedral | Z | (−1,0) | 6 | 12 | 8 | 48 |
| icosahedral | O | (−1,t) | 12 | 30 | 20 | 120 |
| dodecahedral | O | (t,−1) | 20 | 30 | 12 | 120 |
| first star | O | (−1,t′) | 12 | 30 | 20 | 120 |
| second star | O | (t′,−1) | 20 | 30 | 12 | 120 |
| third star | O | (t,t′) | 12 | 30 | 12 | 120 |
| fourth star | O | (t′,t) | 12 | 30 | 12 | 120 |

For every nonzero A-algebra R, the following are asserted:

1. Each selected point, line and plane stays distinct from the others of the same rank. Each is a relative affine subbundle of its stated dimension. Every prescribed containment persists, and no extra vertex–line, line–plane or vertex–plane containment appears, even after any further nonzero base change.
2. The selected vertices span R³. Every selected line contains precisely two selected vertices and lies in precisely two selected planes. Every selected vertex–plane incident pair has precisely two selected intermediate lines, and every partial flag extends.
3. The three generators act as the respective rank changes of the base full flag. Their group acts freely and transitively on all full flags, with the displayed group order; the flag adjacency graph and every face/vertex residue are connected. The geometric affine automorphism group preserving the selected configuration is exactly G.
4. The six O-cases include all characteristics, without inverting 2,3 or5. In particular O/2≅F4, O/3≅F9, and O/5≅F5[ε]/(ε²) with t=2+ε; replacing the last ring by its reduced quotient does not suffice for the assertion.

Please either prove the claims, or identify the first failing case/hypothesis. Exact computations may establish finite matrix, incidence, and flag assertions, but need a mathematical argument explaining why the certificate proves all nonzero base changes, not only several finite-field reductions. No claim of novelty is granted in this packet.
