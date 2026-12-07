# Paper 5: comparison of the frozen reconstruction with the source

## Verdict

**PASS for Theorems B and C, Proposition 3.1, Lemmas 3.2 and 3.3, Lemma 4.1, and Example 4.2.** The actual analytic family, the full coefficient calculation, the canonical cap specialization, the passage to the full canonical sewing circle, and the two-cut argument on one fixed surface all agree with the independently frozen proof. No mathematical fault was found in these statements or their supporting steps.

The three original programs support specified finite algebraic identities. Their actual stdout files have been inspected, including the two printed zero residuals in the program that has no final assertions. The scope notes in §7 prevent those runs, or this agent's new run, from being credited with analytic or isotopy arguments that their code does not execute.

### Freeze and comparison boundary

The independent proof was frozen at **2026-12-07T03:14:26.514197Z**. Its SHA256 is

`7973cf69022baf5f37dc3a8e68c4bb8eb4f4511e22ceb1975d5267426163e5bd`.

The parent then authorized source comparison. The first clock sample in the comparison phase was **2026-12-07 03:14:55 UTC**, before opening the target source. The target source checked here is

`/tmp/complexity_joint_inputs/PART_A/AUDIT/papers/05_2612.00028v2/source/isotopic_cuts_canonical_tangent_tensors.tex`,

SHA256

`1c3a949058d3e527989d4dea9a7b2c11389f452ee982964af44511a460c9434f`.

The frozen proof, standalone program, exact stdout, receipt, and freeze manifest have been preserved byte for byte. The original programs were read and their recorded replays inspected; they were not edited or rerun during this comparison. No manuscript was edited.

## 1. Proposition 3.1: exact comparison of toric sewing and plumbing

The source's unit-disk coordinates \(u,v\) and the frozen proof's \(w_{c,1},w_{c,2}\) are the same normalized cap coordinates. With cap radii \(r_1,r_2\), the actual coordinate changes are

\[
x=r_1u=g_1(z),\qquad y=r_2v=g_2(w).
\]

They give

\[
uv=c\quad\Longleftrightarrow\quad xy=t,
\qquad t=cr_1r_2.
\]

The tensor transformation printed in the source is correct. More generally, for \(x=au\), \(y=bv\), and inverse cap parametrizations \(f=u^{-1}\), \(h=v^{-1}\), the tangent-coordinate pushforward gives

\[
\partial_x=\frac{f'(0)}a\partial_z,\qquad
\partial_y=\frac{h'(0)}b\partial_w,
\]

so

\[
abc\,\partial_x\otimes\partial_y
=c f'(0)h'(0)\,\partial_z\otimes\partial_w.
\]

In derivative-one coordinates this is precisely the coefficient \(q\) in the statement packet. The frozen proof §5 gives the corresponding quotient map on the whole sewn fiber: use the identity on the exterior pieces, and \((x,y)=(g_1(z),t/g_1(z))\) or \((t/g_2(w),g_2(w))\) on the collar. These maps identify the images of the two full core complements, whose common boundary is the full cap circle.

The printed annulus-independence step also has an explicit inverse: extend the first collar coordinate to the other chart by \(u=c/v\); the two quotient maps agree on overlaps and invert each other. Thus the asserted invariance is proved under its stated retention of the germs and parameter. The same maps work for a loop once the two cap neighborhoods in the component are chosen disjoint. **Verdict: PASS.**

## 2. Lemma 3.2: an actual holomorphic family and coordinate

The source and the reconstruction use the same local family \(xy=t\) and the same divisor \(P\) at the first infinity. Both calculate

\[
h^0(\mathcal O(P)|_{X_t})=2,\qquad h^1(\mathcal O(P)|_{X_t})=0
\]

on every fiber. On the central fiber the normalization sequence has the surjective difference-of-values map

\[
H^0(\mathcal O_{\mathbf P^1}(1))\oplus H^0(\mathcal O_{\mathbf P^1})
\longrightarrow\mathbf C.
\]

The source checks flatness directly: \(\mathbf C\{x,y\}\), with \(t=xy\), is torsion-free over the one-variable convergent-power-series ring. Torsion-free modules over this discrete valuation ring are flat. Away from the node the family is locally a product. Therefore the application of Grauert's constant-cohomology theorem has its required properness, flatness, coherent line bundle, reduced base, and constant fiber dimension.

There is an exact identification of the normalized meromorphic sections, not only of their Taylor coefficients:

\[
\boxed{Z_t=F_t.}
\]

Both have coefficient 1 in front of \(z\) at the first infinity and value 0 at the second infinity. Their difference has no pole on a smooth fiber and vanishes at the second infinity, so it is zero. On the central fiber the normalization sequence gives the same uniqueness. The source's ratio

\[
\frac{Z_t(p_{2,1})}{Z_t(p_{1,1})}
\]

is consequently exactly (1.1) of the frozen proof. The denominator is nonzero throughout each smooth fiber parameter: a degree-one map has already taken the value 0 at the distinct second infinity. The local normalizations patch by uniqueness on the full plumbing disk.

The source's phrase about harmless radius reductions is sufficient for its later use. The frozen construction makes those reductions explicit by choosing auxiliary radii \(r_i<a_i<R_i\), with parameter disk \(|t|<a_1a_2\). Since \(a_1a_2>r_1r_2\), the full canonical sewing circle remains strictly inside the analytic domain.

### The Grauert correction

The comparison phase opened Grauert's 1963 correction in full. Its final correction concerns §7, Satz 2: the locus where a base-change map is not bijective need not be closed. The present proof uses §7, subsection 6, Satz 5, p. 64, under constant cohomology. It makes no claim about that general exceptional locus. The earlier amendments adjust internal proof estimates; they do not remove the constant-cohomology conclusion used here. The source's locator and its acknowledgement of the correction are accurate. **Verdict: PASS.**

## 3. Lemma 3.3 and the exact coefficient-index conversion

Let the frozen proof's Taylor coefficients be denoted here by \(\mathcal A_k(z)\) and \(\mathcal B_n(w)\), to avoid collision with the source's pole-indexed functions \(A_m(t),B_m(t)\). Write

\[
\mathcal A_k(z)=\sum_{j=0}^{k-1}a_{kj}z^{-j},\qquad
\mathcal B_n(w)=\sum_{j=1}^{n}b_{nj}w^{-j}.
\]

The exact index conversion is

\[
\boxed{\begin{aligned}
A_0(t)&=\sum_{k\ge1}a_{k0}t^k,\\
A_m(t)&=\sum_{k\ge m+1}a_{km}t^k &&(m\ge1),\\
B_m(t)&=\sum_{n\ge m}b_{nm}t^n &&(m\ge1).
\end{aligned}}
\tag{3.1}
\]

The common local section is a holomorphic function \(H(x,y)\) vanishing on \(x=0\). Every Taylor monomial therefore has the form \(x^iy^j\) with \(i\ge1\). Substitution \(y=t/x\) gives first-side pole order at most \(j-1\); substitution \(x=t/y\) gives second-side pole order at most \(i\). This proves the source's valuations \(A_m=O(t^{m+1})\), \(B_m=O(t^m)\), and the frozen proof's finite-degree statements simultaneously.

The additional source argument about substituting an \(A_m z^{-m}\)-term is also correct. Write

\[
G_1(\xi)^{-m}=\xi^{-m}\sum_{j\ge0}e_j\xi^j.
\]

An individual term of \(A_m\), of order \(t^r\) with \(r\ge m+1\), contributes under \(\xi=t/g_2(w)\)

\[
e_j t^{r-m+j}g_2(w)^{m-j}.
\]

A negative power at \(w=0\) requires \(j\ge m+1\); its parameter order is at least \(m+2\). Thus \(m\ge2\) cannot affect negative powers through cubic order. The source expressly retains the possibility that these terms affect regular matching coefficients. That qualification is necessary and is present. **Verdict: PASS.**

## 4. Theorem B: comparison of every matching equation

To compare the source's temporary general quadratic coefficients, write

\[
g_i(z)=z+a_i z^2+\beta_i z^3+O(z^4),\qquad
d=2a_1^2-\beta_1.
\]

Equation (2.3) of the frozen proof remains the exact coefficient identity for these germs. It gives the following nine values before imposing \(a_1=a_2=1/2\):

\[
\begin{array}{lll}
a_{10}=a_2,&a_{20}=a_1(4a_2^2-3\beta_2),&a_{21}=\beta_2-a_2^2,\\
b_{11}=1,&b_{21}=2a_1a_2,&b_{22}=-a_1,\\
b_{31}=(6a_2^2-3\beta_2)d+(\beta_2-a_2^2)(\beta_1-a_1^2),
&b_{32}=-3a_2d,&b_{33}=d.
\end{array}
\tag{4.1}
\]

Here (4.1) follows by the same coefficient table as in the frozen proof, retaining the two symbols \(a_i\). In particular \(G_i^{-2}\) has constant term \(2\beta_i-a_i^2\), and \(G_i^{-3}\) has coefficient \(3\beta_i\) at order \(\xi^{-1}\). Applying (3.1) gives precisely the source's functions:

\[
\begin{aligned}
B_3&=dt^3+O(t^4),\\
B_2&=-a_1t^2-3a_2dt^3+O(t^4),\\
B_1&=t+2a_1a_2t^2+
\big[(6a_2^2-3\beta_2)d+(\beta_2-a_2^2)(\beta_1-a_1^2)\big]t^3+O(t^4),\\
A_1&=(\beta_2-a_2^2)t^2+O(t^3),\\
A_0&=a_2t+a_1(4a_2^2-3\beta_2)t^2+O(t^3).
\end{aligned}
\tag{4.2}
\]

The source denotes \(\beta_i\) by \(b_i\) during this calculation and denotes \(d\) by \(c\). With that literal symbol replacement, all five source matching equations and all three solved equations are (4.2).

The truncations can be checked individually. The equations for \(\zeta^3,\zeta^2,\zeta\) are multiplied by \(t^3,t^2,t\), respectively. A term from \(B_m\), \(m\ge4\), then still has order at least four. In the \(\zeta\) equation, the first-side term that survives to the needed order is \((\beta_1-a_1^2)A_1\). In the \(\zeta^{-1}\) equation the leading right-side contribution is \((\beta_2-a_2^2)tB_1\), which determines the quadratic term of \(A_1\). In the constant equation, the retained terms are exactly \(a_2B_1\) and \((2\beta_2-a_2^2)B_2\), while omitted terms begin at order three. These are the source's five equations with their printed remainders.

At \(a_1=a_2=1/2\), the evaluations become the frozen proof's formulas (3.3), giving the identical cubic

\[
\frac9{16}-\frac54(\beta_1+\beta_2)+4\beta_1\beta_2.
\]

Because all coefficients used in the complete determining system are fixed by the two third jets, the source's exclusion of all fourth and higher germ coefficients is proved. **Verdict: PASS for the general cubic and for its interpretation as an actual Taylor coefficient.**

## 5. Exact relation to CapRigidity Proposition 5.1

The version-specific primary PDF cited by the target was opened during comparison:

<https://hexagonmath.org/pdf/2612.00005v1>.

It is the eight-page paper titled _One cap determines every boundary length in Grothendieck's conformal surgery_. Proposition 5.1 is on PDF page 6, printed page 6. The current website overview mixes a later title and abstract into its version page, but the explicit version-1 PDF contains the cited proposition and its actual formulas.

To avoid symbol collisions, write that proposition's coefficients as \(b_{\rm cap},c_{\rm cap}\):

\[
w(z)=\kappa z(1+b_{\rm cap}z+c_{\rm cap}z^2+O(z^3)),
\]

\[
b_{\rm cap}=\frac{A_0+A_1-A_\infty}{2A_0},\qquad
c_{\rm cap}=\frac{A_0+2A_1-A_\infty+(A_0+6)b_{\rm cap}^2}{4A_0+6}.
\]

The morphism to the derivative-one germ used in Theorem B is the scalar coordinate change

\[
g(z)=w(z)/\kappa
=z+b_{\rm cap}z^2+c_{\rm cap}z^3+O(z^4).
\]

With the positive frame normalization, \(\kappa=1/r\), so this is exactly \(g=rw\) in the frozen proof. In particular,

\[
a=b_{\rm cap},\qquad \beta=c_{\rm cap}.
\]

The general projective connection of that proposition is

\[
P(z)=\frac{A_0}{z^2}+\frac{A_1}{(z-1)^2}
+\frac{A_\infty-A_0-A_1}{z(z-1)}.
\]

Set \((A_0,A_1,A_\infty)=(A,1/2,1/2)\), \(A=(1+\lambda^2)/2\). This becomes exactly the rational Schwarzian \(R(z)\) in the frozen proof (4.4). The local developing maps are the same up to a Möbius factor: both are a scalar multiple of \(w^{-i\lambda}\). Thus the connection identity, its simple-pole comparison, and its constant comparison agree term for term. They give

\[
b_{\rm cap}=\frac12,
\qquad c_{\rm cap}=\frac{A+1/2+(A+6)/4}{4A+6}
=\frac5{16}+\frac{1}{16(\lambda^2+4)}.
\]

Substitution into the generic cubic cancels both linear fractions and gives the displayed canonical coefficient. This also verifies that the target's reference to division by the first derivative preserves the normalized coefficients it uses. **Verdict: PASS.**

## 6. Lemma 4.1, Theorem C, and Example 4.2

### The two length pairs and their relation

The source defines

\[
b=r^{-1}(r(1)^2/r(2)).
\]

This is literally the frozen proof's \(\alpha\). Both use the same \(\rho=r(1)^2\). The source orders the unequal pair as \((2,b)\); the frozen proof orders it as \((\alpha,2)\).

The exchange has an explicit morphism. Interchange the two component charts and send the fixture coordinate \((x,y)\) to \((y,x)\). This is a holomorphic isomorphism

\[
X_{\alpha,2}(t)\longrightarrow X_{2,\alpha}(t)
\]

with the simultaneous label permutation exchanging the two pairs of retained markings. On the normalized sphere, whose four coordinates are \((\infty,1,0,\Lambda)\), that label permutation is renormalized by

\[
u\longmapsto\Lambda/u.
\]

It takes the newly first infinity, first 1, and second infinity to \(\infty,1,0\), and the remaining point to \(\Lambda\). Therefore the normalized cross-ratio is unchanged by this simultaneous component swap for \(t\ne0\); holomorphy extends the identity to \(t=0\). This proves the exact relation between the two ordered constructions.

The frozen proof's exact positive difference is

\[
c_0-c_1=\frac{8b^2+7}{12800(b^2+4)}.
\]

The source's stated lower bound follows directly:

\[
\frac{8b^2+7}{12800(b^2+4)}-\frac7{51200}
=\frac{25b^2}{51200(b^2+4)}>0.
\]

Thus the precise source inequality is valid.

### The phase and the actual sewing circle

Both proofs first establish a common holomorphic disk with radius greater than \(\rho\). Their difference function \(H\) has the strictly nonzero cubic just computed. Define

\[
U=\{c\in S^1:H(\rho c)\ne0\}.
\]

It is a nonempty open subset of \(S^1\). The source selects its first member in a fixed enumeration of dyadic roots of unity; density ensures existence. The frozen proof selects the least angle maximizing \(|H|\); the positive maximum ensures membership in \(U\). These are two exact choice rules in the same explicitly proved nonempty set. No equality of their selected phases or biholomorphism between fibers at different selected phases is asserted or needed.

At every selected phase the relation \(g_1g_2=\rho c\) identifies the original full cap boundaries. Proposition 3.1 identifies that fiber with the actual toric sewing of the original cores. Unequal fourth coordinates exclude a label-preserving isomorphism through the unique three-point normalization. **Verdict: PASS for Lemma 4.1.**

### The two cuts on the fixed surface

The source fixes the unequal fiber as \(X\) and its sewing circle as \(C\). Cutting recovers exactly the original two bordered cores. The uniqueness of their intrinsic hyperbolic metrics with geodesic boundary follows by reflection into the double and complete uniformization, as made explicit in the frozen proof.

The geodesic representative of the essential nonperipheral class is embedded and isotopic to \(C\), with puncture labels fixed. The source cites the classical geodesic and isotopy results; the frozen proof provides the axis nonintersection argument and uses Epstein's compactly supported ambient isotopy theorem. The cut geodesic has the same length on its two banks. In oriented arclength coordinates the identification is

\[
u_-=-u_++u_0,
\]

so the two cap angles satisfy a constant product. This proves toric compatibility of the second cut.

The source's last contradiction has the same explicit quotient morphism as the frozen proof. Equality \(q(C_{\rm geo})=t_*\) gives \(r(\lambda)^2=r(1)^2\); injectivity gives \(\lambda=1\), and the phase is fixed by the nonzero complex tensor. The two labelled capped normalizations identify with the two balanced canonical caps. Their core maps preserve the pointed disk coordinates and the equation \(w_+w_-=t_*/\rho\), and hence descend to a label-preserving biholomorphism from \(X\) to the balanced fiber. Their inverse core maps descend to its inverse. The differing fourth coordinates exclude this morphism.

Finally, the source verifies the metric assertion explicitly: equal-length boundaries glued by arclength have the smooth signed Fermi metric \(du^2+\cosh^2u\,ds^2\); their other ends are complete cusps. Complete hyperbolic uniqueness identifies it with the ambient metric. This confirms that the contradiction uses the asserted complete-hyperbolic representative. **Verdict: PASS for Theorem C, on one fixed labelled surface.**

### Example 4.2

This example uses **radius pairs** \((1,1)\) and \((2,1/2)\). The corresponding boundary length parameters are exactly

\[
(r^{-1}(1),r^{-1}(1)),\qquad
(r^{-1}(2),r^{-1}(1/2)).
\]

All four inverse values exist since the radius range is \((0,4)\). With phase 1 both tensor products equal 1. An isomorphism of labelled cut objects would extend over each full cap and, after placing its three labels at 0, 1, and infinity, would be the identity Möbius map. It would preserve the individual radius in the specified frame. The first radii 1 and 2 contradict that preservation, so the cut objects are distinct. The example makes no additional assertion about equality or inequality of their underlying uncut spheres. Its printed scope is correct. **Verdict: PASS.**

## 7. Exact scope of the three delivered programs and the new check

The existing receipt `checks/ORIGINAL_COMPUTATION_REPLAY.json` records unchanged source hashes and successful executions. I inspected every delivered source and every actual stdout. No additional execution was performed during comparison.

### `fork2_toric_check.py`

Source SHA256: `2dfb03d59e2baa593a168735de6ac8dd5e3643b0d19b124aca3b5e87cbde0dd5`.

This program symbolically reverts both germs, retaining cubic, quartic, and quintic input coefficients, computes Laurent powers, and recursively matches the coefficient arrays. For the cubic answer, its needed values are determined already by parameter indices \(n\le2\) and pole indices \(m\le3\). In that part of its recurrence the dependency chain is finite: the \(n=0\) diagonal determines the leading \(B\)'s, \(n=1\) determines their next terms and the first constant, and \(n=2\) determines \(A_{1,2}\), the cubic \(B_{1,3}\), and the second constant. Larger retained ranges do not replace the analytic pole-order proof; the displayed recurrence agrees with that proof on every needed coefficient.

Its terminal comparisons are printed, with no `assert` on those comparisons. Therefore exit status 0 by itself would establish only execution. The inspected stdout additionally supplies the mathematical comparison values:

```text
t^1: 1
t^2: -1/2
t^3: (64*b1*b2 - 20*b1 - 20*b2 + 9)/16
difference from the paper's cubic coefficient: 0
cap coefficient: 0
```

Those actual residuals confirm its stated algebraic comparisons.

### `VOL_IV_B_COMBINATORIAL_independent_plumbing_cubic.py`

Source SHA256: `42722f5e8b20227aabb2325168502945ed1709696d955224a038c734a81611e3`.

This program checks the reversion formulas through degree five with unrestricted fourth and fifth coefficients on both germs. It forms inverse Laurent powers, solves nine specified matching slots for nine unknowns, asserts uniqueness of the solution, asserts absence of those higher symbols in the solution, and then asserts the generic cubic and its canonical substitution. It also checks the actual current lower bound \(7/51200\). Its recorded solution is exactly (4.1), with the cubic first-pole coefficient written in expanded form:

\[
13a_1^2a_2^2-7a_1^2\beta_2-7a_2^2\beta_1+4\beta_1\beta_2.
\]

The printed `assertions: all passed` follows executable assertions. The sufficiency of the nine slots for all convergent germs uses Lemma 3.3; its program comment correctly points to that mathematical input. The original authorship chronology claimed in its header is a historical declaration; this comparison establishes the code's current algebraic scope and its delivered replay output.

### `VOL_IV_B_COMBINATORIAL_plumbing_coefficients.py`

Source SHA256: `863da2a00cc2a67fee2d880ad552ac858f5a1c089aae0a9abc731888df440bc2`.

The program explicitly describes itself as source-informed. It inserts the selected first-side terms and expands inverse powers of the **second** germ, where fourth and fifth coefficients are retained. The generic cubic, the three second-chart Laurent coefficients, the first-chart constant, and the canonical substitution agree exactly with the reconstruction. Its `higher_germs_absent` assertion concerns the retained second-germ symbols \(\gamma_2,\delta_2\). The first-germ higher terms have already been omitted from its ansatz; their irrelevance is supplied by the proof and the other computations.

Its check named `strict_coefficient_gap` verifies

\[
\frac{16/289-1/20}{64}=\frac{31}{369920}.
\]

That arithmetic identity is true. It is not the \(7/51200\) bound used in the present Lemma 4.1. The current bound is separately checked by the independent program above and follows from the exact inequality in §6 of this comparison.

The remaining checks concern two explicit rational cross-ratio examples, labelled `polish` and `run2`, with parameters \(9/11\) and \(99/101\). They test derivatives, roots, marked-point positions, and an injectivity-radius inequality for the displayed polynomial map. They are auxiliary checks of those examples; they do not calculate the radius function \(r\), the chosen canonical phase, or the geodesic cut of the fixed surface in Theorem C. The actual stdout reports 32 true checks. The recorded replay preparation created the expected output directory because this program writes to `audits/conformal` without creating that directory itself; its source remained unchanged.

### This agent's newly frozen check

`BLIND_PLUMBING_ISOTOPY_CHECK.py` solves 16 Laurent matching equations through quartic order and derives the Schwarzian coefficient independently. It includes a solvable Möbius family and a deliberately incorrect mixed-term control. The fourth-germ symbols genuinely remain in its quartic result, with nonzero polynomial derivatives, while its cubic is independent of them.

For precision, its `inverse_jet` is called with order 4. The fifth-germ symbols are consequently discarded by that proved order bound before the finite solve. The printed zero derivatives with respect to those fifth symbols record that truncation's consequence; they are not an additional cancellation experiment retaining fifth-order inverse jets. The all-higher-jet conclusion is proved by the complete coefficient-dependency argument in the frozen proof. The original nine-slot program separately retains and checks the fifth-order inverse jets. This scope clarification leaves the frozen source, stdout, and mathematical proof intact.

None of these finite programs constructs the proper family, applies cohomology base change, proves the Laurent pole bounds for every convergent germ, extends full caps into collars, evaluates \(r^{-1}\), or proves the fixed-surface isotopy contradiction. Those steps are established by the source's mathematical proofs and the independent reconstruction. The actual relation is explicit: the proofs identify a finite list of coefficients of the analytic family, and the programs calculate that list exactly.

## 8. Comparison exposure and sources

After the freeze, the following were read: the target source's theorem statements, §§3–4 in full, the following data-retention discussion through source line 479, its CapRigidity/Grauert bibliography entries, and keyword-location hits elsewhere; the three delivered original programs; their existing replay receipt and actual stdout files. No prior narrative target review or other agent's mathematical reconstruction was read during this comparison.

To locate the cited cap input, a filename-only inventory of source files was made, followed by a coefficient-location scan and lines 640–710 of the available version-3 cap source. The exact cited version-1 PDF was then opened and its Proposition 5.1 checked directly. This background exposure occurred only after the target-proof freeze. Grauert's 1963 correction was opened in full. A background search for that correction also returned a target-paper metadata snippet; it was received in this already authorized comparison phase.

Additional primary sources opened in this phase:

- CapRigidity version 1: <https://hexagonmath.org/pdf/2612.00005v1>, Proposition 5.1.
- Grauert correction: <https://www.numdam.org/item/PMIHES_1963__16__35_0.pdf>, pp. 35–36.

The companion JSON records the source hashes, timestamps, exact mappings, statement verdicts, inspected output hashes, and these scope clarifications. The mathematical assessment here is confined to B/C and the specified supporting results; it makes no assessment of the target's other main theorem, historical credit, or boundary-welding section.
