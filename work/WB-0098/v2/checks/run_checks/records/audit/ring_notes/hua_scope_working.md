# Hua v3: directly checked comparison notes

Checker: GPT-6 Astra Pro; separate reasoning-effort setting not exposed. Date 2026-12-02. Local primary `external/rings/hua.txt` checked against current article landing page `https://hexagonmath.org/2611.00125v3` (web ref turn772420051view0). Landing page labels v3 November 5, 2026 and says Part 2 revised November 23. Do not assign November 23 indiscriminately to every Part 1 theorem. No Lean execution performed by this checker.

## §42, printed pp208–212
- Th42.1 pp209–210 gives the all-commutative-ring closure criterion, including zero divisors, for all integer n. Its three equivalent orbit/fixed-point/identity conditions are equivalent to F_n(alpha)=0; the Bezout identity, not domain cancellation, supplies the converse. It also gives vertex and affine-iterate formulas. This is a known input, not a new paper2 theorem.
- Counterexample42.2 p210 refutes the source's tentative coefficient A_n=F_{n-2}-U F_{n-1}; the corrected coefficient in Th42.1 is F_{n-2}-U F_n. The source's apparent F_n(alpha)=1 conclusion is editorially read as zero.
- Unnumbered strip-polygon theorem pp210–211 includes the unimodular alpha=-2 and improper determinant -1 families over any nonzero ring of characteristic p, including composite characteristic and the char2 square. Characteristic zero means infinite order. No novelty for noticing the square exception alone.
- Scope exclusion p212: does not prove complete classification of regular realizations, the (alpha,beta) pinned parameter scheme, the product F_n=product Psi_d, reduction Psi_p mod p, parabola polygon, or descent/gerbes. Faithful-fiber representing loci and full ramification statements remain beyond this theorem.

## §66, printed pp336–342 (direct reads)
- Unnumbered fidelity statement pp336–337: over EVERY nonzero Z[alpha]/(alpha^2+alpha-1)-algebra, the twelve listed icosahedral vertices are distinct, no three distinct vertices are collinear, and a face plane contains no extra vertex. Proof uses unit minors and finite permutation word tables. This is stronger than a field-only or good-characteristic result and already includes chars2 and5, nonreduced algebras. The margin questioning char2 does not refute these specific properties.
- Unnumbered group-order statement pp338–339: generated affine/permutation group has order120 for every such algebra and acts faithfully on twelve vertices. It does NOT identify it with H3=A5×C2, prove full incidence automorphism equality, or prove the thirty listed pairs form the edge orbit. The latter are precise remaining additions for a nine-model paper, not the integral icosahedron alone.
- Example66.2 pp339–340: unique affine quadratic polynomial through the vertices up to scale, invariance, half-discriminant1, polar determinant2, homogeneous discriminant -alpha-3 of norm5; singular locus char5. Do not confuse quadratic smoothness in char2 with invertibility of its polar matrix.
- Th66.3 pp340–341: universal barycentric reflection formulas in all ranks over all commutative rings, involutivity and distant commutation; cubic annihilator of adjacent product; exact adjacent orders3,4,5 with alpha=-1,0,golden. It explicitly does NOT prove arbitrary regular realization has this normal form.
- Th66.4 pp341–342: all-ring cyclic-matrix divisibility criterion for adjacent-product powers; real-cyclotomic identity x^d Psi_p(x+x^-1)=Phi_p(x); exact-order iff Psi_p(alpha)=0 over characteristic-zero fields. General positive-characteristic exact-order analysis excluded. The all-ring power criterion is already there.

## §68, printed pp346–349 (direct reads)
- Th68.1 p347: normalized model's linear centralizer and U_rho formulas ON R-POINTS, functorially for all commutative R; unique c+t*pi tensor ctilde, invertibility iff c and c+t*rho units. Torsor parameterization of normalized starting points. Formal group-scheme/projective lifting statements not claimed by this theorem.
- Th68.2 p347: over a FIELD, arbitrary mu_i including char2, full invariant-subspace list (0,E,center line,C, and Z_i',Z_i* for beta_i=0).
- Th68.3 p348: corrected restriction to C; if all beta_i nonzero, irreducible iff rho nonzero when n>=1; n=0 exception. The historical c) of scan82 missing rho is false. This is completed by the edition.
- Th68.4 p348: all-ring basis version Abar iff Bbar (distant commuting pseudo-reflections plus a pinned orbit basis versus normalized pairing/units data). Everywhere-nonzero covectors unnecessary.
- Th68.5 p348: rigid classification of pinned, normalized, nondegenerate FREE realizations by 2n+1 scalars (lambda_i units, beta_i arbitrary); unique conjugacy preserving pin and equality of parameters under intertwining. This MUST be credited precisely; it is not merely a centralizer theorem.
- Th68.6 pp348–349: extends A iff B to arbitrary modules with STRONG freeness = independent direct summand, and gives a Z counterexample for weak independence (s0=e0,a0=e1,a0'=2e0*). Global orbit basis forces E free; nonfree bundles can only have local starting pins.
- Th68.7 p349: over LOCAL rings, necessary and sufficient intrinsic conditions for a starting vector, including F2 residual field; fixed-completion criterion over arbitrary rings. Requires the upper triangular pairing conditions; full Abar also needs the other distant-zero half.
- Explicit exclusions p349: group-scheme U_rho and smoothness, projective-base automorphism theorem, flag torsor, counts scans79–80, and Zariski-local formulation on a general base. Routine globalization is not itself supplied as a theorem here.

Read ranges: hua.txt10820–11064,17670–17795,17805–18055,18175–18435. Some surrounding unrelated text appeared; it is not being audited. Relevant §66 opening model conventions pp333–336 still to read to give exact parameter formulas if needed. No new adjoint proof audit read.

## Final correction, 2 December 2026

The full opening model conventions in §66 were subsequently read. The definitive locators and scope are in HANDOFF.md. In particular, Theorem66.1 is printed p338. The primary current transcription of cote72 scan083 explicitly includes rho nonzero; the crossed-out sentence on scan081 also includes it. Do not retain the earlier broad characterization of the source as omitting rho. Hua compares a particular different clause; that is not a blanket defect of Grothendieck’s statement.
