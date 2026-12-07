# Root literature comparison and citation proposal

Model: GPT-6 Astra Pro (OpenAI), ChatGPT Work; exact effort selector not exposed. Date:7December2026. This is a source-aware literature check, not an independent reconstruction of the target theorems. All three target statements and their proofs were already read before this search. No earlier proof of the particular canonical-cap isotopy counterexample is asserted.

## Search and sources actually inspected

The root searches covered: canonical tangent tensor/isotopy/plumbing; plumbing/cubic/cross-ratio coordinate germs; conformal surgery/toric/Grothendieck; four-punctured-sphere third-order plumbing; canonical cap-radius fibers; two-sphere sewing expansions; Yamada variational formulas; Radnell–Schippers rigged sewing; Maloni–Series trace polynomials. Both search engines were used. Exact target and same-series results appeared, including the later2612.00005v2 consolidation andv3 reduction; those are chronology evidence, not independent anticipation. Root opened current targetv2, RadiusDomainv2 and CapRigidity metadata, but does not claim that metadata authenticates a mathematical proof. The actual source audits are separate.

Three relevant external works were obtained in machine-readable source where available:

1. Radnell–Schippers, *Quasisymmetric sewing in rigged Teichmueller space*, arXiv:math-ph/0507031v2 (revised22November2005), publishedCommun.Contemp.Math.8(2006),481–534. Download https://arxiv.org/src/math-ph/0507031 is62229bytes,SHA256d777286ff3757164a2eafbf22f382dfa55b042bf59373b704617eef29280605c. Root read actual TeX definitions and cap/border conversion lines1937–2188, the preceding morphism-extension remark, and holomorphic sewing lines3300–3380. The arXivPDF requests returnedHTTP500; the independent MPI2005-63 PDF at https://webdoc.sub.gwdg.de/ebook/serien/e/mpi_mathematik/2005/63.pdf was fetched (406822bytes,SHA2567006d9b615e106edc1bf0132fb8995189cfaa99a3075c55df357e41a09fb843e). Its actual text confirms Theorem5.9 and Theorem6.7. The source theorem counters and displayed formulas agree with the inspectedv2TeX. The PDF is an earlier preprint witness, not falsely identified as thev2PDF.

2. Yamada, *Precise variational formulas for abelian differentials*, KodaiMath.J.3(1980),114–143,DOI10.2996/kmj/1138036124. Original journalPDF https://www.jstage.jst.go.jp/article/kodaimath1978/3/1/3_1_114/_pdf/-char/en is1883223bytes,SHA25653a8a290d852b6c7276939bb6c27336ac8cb1c701c7d14f551fa99f1fecb6d15. Actual text read: pinching construction printed115–116, Theorem3 and its analyticity consequence printed123–125, Theorem4 and recurrence printed125–128, Example1 printed140–142. Direct page images of printed125,126,140 were viewed by root; OCR was not relied on for their key displayed formulas. Theorems3–4 give the convergent expansion of the normalized fundamental bidifferential and explicit coefficients for fixed pinching coordinates. Example1 explicitly studies a normalized meromorphic coordinate on a sewn genus-zero surface. No machine-readable TeX was located for this1980 work.

3. Maloni–Series, *Top terms of polynomial traces in Kra's plumbing construction*, arXiv:1001.2515. Source archive503965bytes,SHA256a1b65d4bde53605215e91a52e778acbc524d40441d9b00687edb022d03616266. Root read ms.tex introduction, main trace-polynomial theorem and object definitions lines120–300. The theorem relates highest polynomial trace terms to Dehn–Thurston coordinates in Kra's projective plumbing. The local gluing relation is explicitly a coordinate product. No claim is made that this inspected theorem supplies the current cap-radius fiber or the displayed canonical cubic coefficient; a conversion to those claims is not established by this bounded reading. This is retained as a related-source check, not a purported theorem of nonrelation.

All external source files, page images and extracted texts remain in /tmp and are excluded from the delivered ZIP. Their identities and actual reading scopes are the record.

## Exact comparison: rigged surfaces and the current full caps

Let J(z)=1/z. Radnell–Schippers Theorem5.9 sends a pointed surface with disjoint disk-coordinate germs phi_h to the complement of the full coordinate disks, with boundary parametrizations J o phi_h. Its inverse attaches the parametrized unit disks. Their morphism-extension remark gives the extension on an attached disk explicitly by phi_2^{-1} o phi_1; hence the same construction checks morphisms as well as isomorphism classes.

For the target's canonical cap coordinate w_h, put phi_h=w_h. Removing phi_h^{-1}(D) removes exactly the retained full cap. Reattaching the disk by the displayed boundary parametrization returns the identical pointed conformal surface: on the original complement use the identity, and on the inserted disk use w_h^{-1}. The formulas agree on the circle, and in the analytic case on collar extensions. They are inverse to the corresponding cut map.

For one edge with the target relation w_h*w_hprime=c, choose the riggings psi_h=1/w_h and psi_hprime=c/w_hprime. Then the ordinary rigged sewing map is

psi_hprime^{-1} o J o psi_h = w_hprime^{-1}(c/w_h).

This is literally the target's toric boundary pairing. Applying this independently at all disjoint flag circles, including two distinct flags on a loop, yields the same quotient surface and the same componentwise gluing maps. Rotating a cap coordinate w_h by xi_h rotates its displayed pairing phase by xi_h*xi_hprime; the formula above commutes with these changes, so it descends when coordinate phases are forgotten. This gives the precise relationship, rather than a categorical assertion that the constructions have unrelated data.

The target's extra geodesic assertion is verified by the printed Fermi metric du^2+cosh^2(u)ds^2: equal boundary lengths make the toric map an arclength isometry, and the even coefficient joins the two metrics smoothly. Thus Proposition5.2 is the restriction to canonical full caps and equal-length pairings of this known cap/border passage, together with the stated metric compatibility. The current proof of that restriction can remain; the prior cap/border correspondence should be credited.

## Exact comparison: Yamada's expansion and the normalized cross-ratio

Choose disks |zeta|<R1,|eta|<R2 in the target. Set z1=zeta/R1,z2=eta/R2 and epsilon=t/(R1*R2). Yamada's gluing equation z1*z2=epsilon is then the target equation zeta*eta=t. The identity maps on the two component complements and these rescalings on the node annulus give inverse biholomorphisms between the two sewn fibers. Thus his fixed-coordinate degeneration applies to these exact genus-zero fibers.

Let omega_t(P,Q) be the fundamental normalized bidifferential. On a sphere with the target meromorphic coordinate Z_t it is

omega_t(P,Q)=dZ_t(P)dZ_t(Q)/(Z_t(P)-Z_t(Q))^2.

At the first marked infinity use the fixed local coordinate u=1/z. The target's pole normalization is Z_t=1/u+O(1). Since dZ_t(P)=-du/u^2+O(du), direct substitution gives

dZ_t(Q) = -[omega_t(P,Q)/du(P)] at P=p_1,infinity.

This differential has its only pole at p_1,infinity, of order2, and has zero residue. Its primitive on the punctured sphere is single valued; choosing value zero at p_2,infinity gives exactly the target Z_t. A second such primitive differs by a constant and the prescribed value forces that constant to vanish. Consequently

Z_t(Q)=-integral_(p_2,infinity)^Q [omega_t(p_1,infinity,R)/du(P)],
Lambda(t)=Z_t(p_2,1)/Z_t(p_1,1).

Yamada's convergent fixed-coordinate expansion therefore gives the Taylor expansion of this same normalized coordinate after a linear evaluation, integration and the displayed scalar division. The target calculates the concrete cubic for a1=a2=1/2 and then specializes to canonical cap coefficients; it does not need to be identified with an earlier printed formula that was not found. The general convergent expansion machinery, including a genus-zero coordinate example, is an earlier result and should be credited alongside the existing classical plumbing references. No new proof of Yamada's general theorem is inserted into the manuscript.

## Proposed minimal source additions — not yet inserted

Credit addition after the introductory classical-plumbing paragraph:

```tex
Convergent variational expansions for fixed-coordinate plumbing were obtained by Yamada \cite[Theorems~3--4, pp.~123--127; Example~1, pp.~140--142]{Yamada}. The cubic calculation here extracts the normalized four-point coefficient needed for the canonical-cap comparison.
```

Credit addition immediately before Proposition5.2:

```tex
The passage between full cap coordinates and parametrized boundaries is the border--puncture correspondence of Radnell and Schippers \cite[Theorem~5.9]{RadnellSchippers}; their Theorem~6.7 proves holomorphicity of sewing. The next proposition records its restriction to canonical caps with equal-length pairings, including the compatibility of the sewn hyperbolic metric.
```

New bibliography entries must specify Yamada's journal/DOI and Radnell–Schippers's arXivv2 locator explicitly. Date and a single closing check sentence will accompany the correction. The printed theorem statements and the existing arguments are retained. Before insertion, a separate reader is to check the source scope, exact comparison and credit assessment. The credit additions are proposed under the prompt's literature-credit requirement, not as mathematics corrections. No new mathematics finding is claimed from these readings.
