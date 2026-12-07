# Supplementary final check: external-cap reconstruction

## Decision and scope

**Accept C18 and C19 as inserted. The exact final PDF passes direct visual inspection of all 18 pages. No further mathematical or presentation correction is required by this bounded check.**

Reviewer: GPT-6 Astra Pro (OpenAI), ChatGPT Work; exact effort selector not exposed. This is a source-aware, nonauthor final delta/referee check of the supplementary dependency repair discovered during paper88. It does not replace the original whole-paper audit or claim a new independent reconstruction of every theorem of paper5. The reviewer did not author either replacement or the root precheck.

The current source and PDF checked here are:

- Source: `next_version/isotopic_cuts_canonical_tangent_tensors.tex`, SHA-256 `5e904cc718790df9dc31eb31a42d423d84bd6083049bacce2f7761f4d66a6942`.
- PDF: `next_version/isotopic_cuts_canonical_tangent_tensors.pdf`, SHA-256 `8d2877772d404fe0bed56e0cc2462cdd8cb8946be6b9a0c9161177d228ed04fc`, 18 pages.

The entire current source was read, with the initially truncated middle reread in explicit source segments. The two exact replacement blocks, their mathematical prerequisites, and every subsequent use were checked. The records read before this check were paper88's `EXTERNAL_CAP_NUMERICAL_DATA_ANALYSIS.md`, `EXTERNAL_CAP_RECONSTRUCTION_PROPOSAL.json`, and `ROOT_EXTERNAL_CAP_CORRECTION_PRECHECK.md`. Their claims were compared with the actual current paper5 definitions and proofs; the precheck's acceptance was not substituted for the checks below.

Only this Markdown and its companion JSON were written in the paper5 audit tree. No source, CHANGES, REVIEW, event, ledger, or archived file was edited. The previously frozen paper88 independent reconstruction remains immutable.

## 1. Exact delta and preserved closure

The source was compared byte for byte with
`records/prior_external_cap_correction/next_version/isotopic_cuts_canonical_tangent_tensors.tex`.
Its SHA-256 is `c6a9b8cdf57b3893f563ff4071f13d37187c2d919e1aa6a988a178601e245870`.

There are exactly two changed line blocks:

| Change | Archived source | Current source | Verified content |
|---|---:|---:|---|
| C18 | Line 469 | Lines 469–473 | External-cap reconstruction, its inverse on objects and morphisms, and the prescribed-domain equation |
| C19 | Line 579 | Line 583 | Version-three provenance now names the mathematical reconstruction correction |

Replaying the exact C18 literal from the frozen proposal against the archived source, followed by the exact C19 sentence replacement, reproduces the complete current source byte for byte. The previous assertion “Merely storing their radii does not produce that groupoid” is absent. The subsequent isotopy sentences remain literal matches. All other source text, including Theorems A–C, their proofs, Corollary 2.3, Proposition 5.2, and the later moduli and welding arguments, is unchanged by this supplement.

The original closure is retained with its original timestamp, **2026-12-07T04:05:57.259299+00:00**, original verdict, and original count of zero new mathematical findings. That zero-finding conclusion is a historical claim superseded by the newly discovered C18 error; it is not retroactively made accurate by this repair.

The archived source and PDF hashes equal those in that closure. The archived REVIEW and CHANGES hashes also equal their recorded closure hashes:

| Preserved artifact | SHA-256 |
|---|---|
| Original source | `c6a9b8cdf57b3893f563ff4071f13d37187c2d919e1aa6a988a178601e245870` |
| Original PDF | `fa021c379db5691cac603df6fca96d8d7dee695edd135f2df6f54247ceeeb36b` |
| Original REVIEW | `6f73d576ccfbe89a47025d1cdb6c16a0a850f7369418b0fed98c03af52b04ce5` |
| Original CHANGES | `48e04b63f167f5d2af12954e3e44f441d48f6b373a21d10254094ee0d1145cce` |
| Original closure JSON | `2fbee609241ad62011c889f64cb843346cc694c523edff536ac68c4256ef516a` |

This establishes preservation of the actual previous artifacts, rather than only preservation of a description of them.

## 2. Reconstruction on objects

Retain the labelled stable graph, the marked normalization components, and their tangent frames. Write \(\mathcal H\) for active flags, \(E\) for paired edges, and \(L\) for external active flags. The paper's variable is exactly

\[
s_h=(\ell_h/(2\pi))^2>0,
\]

not a logarithm of length. Its canonical cap and radius are \(D_h(s)\) and \(r_h(s)\). The pointed disk coordinate \(w_h\) has derivative \(1/r_h\) in the chosen frame. The actual toric pairing and tensor satisfy

\[
w_hw_{h'}=c_e,\qquad
q_e=c_e r_h(s)r_{h'}(s).
\]

The definitions of \(P\), \(D\), and \(F\) give

\[
F_h(s)=\log r_h(s),\qquad
(PF(s))_e=\log(r_h(s)r_{h'}(s)),\qquad
(PF(s))_l=\log r_l(s),
\]

\[
(Ds)_e=s_{e,+}-s_{e,-}.
\]

The current Theorem A and Proposition 2.2 supply the exact inverse of

\[
(s,c)\longmapsto(PF(s),c,Ds).
\]

I reread the actual positive-Hessian, positive-recession, boundary-exclusion, analytic-inverse, and equivariance arguments. They identify a unique positive \(s(y,d)\) for every \(y\) in the stated admissible image and every difference vector \(d\). The supplementary argument invokes precisely this inverse, with its already-stated radius and canonical-core inputs; it makes no assertion of an inverse outside that image.

Define the full-cap presentation \(\mathcal G_0\) by canonical cap systems with equal paired lengths and actual pairings, over the retained normalization. Define \(\mathcal N_0\) by the same normalization together with admissible tensors \(q_e\ne0\) and external radii \(r_l>0\), in the retained frames. The forgetting map is

\[
U:(D_h(s),c_e)\longmapsto
\bigl(q_e=c_e r_h(s)r_{h'}(s),\ r_l(s)\bigr).
\]

To reconstruct, use exactly the newly displayed coordinates

\[
y_e=\log|q_e|,\qquad y_l=\log r_l,\qquad
c_e=q_e/|q_e|.
\]

Positive paired lengths agree exactly when their squares agree, hence exactly when \(Ds=0\). Define

\[
R(y,c)=\bigl(D_h(s(y,0)),\ w_hw_{h'}=c_e\bigr).
\]

The recovered length is \(2\pi\sqrt{s_h(y,0)}\), with the exact constant and positive square root fixed by the original definition. The source correctly states that formula.

For any full-cap object, \(s(PF(s),0)=s\) by the inverse theorem. Canonical-core uniqueness then gives the same full caps, and the retained phase gives the same actual pairing. Thus \(RU\) is the identity in the fixed framed presentation. Conversely, \(PF(s(y,0))=y\) and the reconstructed phase is \(c\). Exponentiation recovers the prescribed radius products and external radii, giving \(UR=\mathrm{id}\). These equalities prove the reconstruction of all canonical embedded cap domains from the complete numerical tuple; no isolated-radius reconstruction is asserted.

The boundary cases within the stated combinatorial scope are also covered. A loop uses its two distinct flags in \(P\) and \(D\). If \(E\) is empty, the phase and difference factors are points and the reconstruction is the product of the component radius inverses. A component with no active flags contributes no cap or length coordinate, while its entire marked normalization and its component maps remain retained.

## 3. Morphisms and precise frame transport

The proposed inverse keeps the underlying conformal component maps. The following calculations verify that these maps preserve the reconstructed domains and actual pairings.

First change a tangent frame by \(e_h'=a_he_h\), with \(a_h\in\mathbb C^\times\). Requiring the pointed disk coordinate to have positive radius coefficient gives

\[
r_h'=\frac{r_h}{|a_h|},\qquad
w_h'=\frac{|a_h|}{a_h}w_h.
\]

For an edge this yields

\[
q_e'=\frac{q_e}{a_ha_{h'}},\qquad
c_e'=c_e\frac{|a_ha_{h'}|}{a_ha_{h'}},\qquad
y'=y-P\log|a|.
\]

The vector \(s\), and therefore \(d\), does not change. These equations show exactly how the numerical presentations in different frames represent the same full cap system. Theorem A's frame equivariance is the required inverse transformation.

More generally, let a label-preserving conformal normalization isomorphism \(f\) satisfy
\(f_*e_h=A_he_h^{\mathrm{target}}\). Pushing forward the derivative of the normalized disk map gives

\[
r_h^{\mathrm{target}}=|A_h|r_h^{\mathrm{source}},\qquad
q_e^{\mathrm{target}}=A_hA_{h'}q_e^{\mathrm{source}}.
\]

The target normalized disk coordinate must consequently satisfy

\[
w_h^{\mathrm{target}}\circ f
=\frac{A_h}{|A_h|}w_h^{\mathrm{source}}.
\]

Thus its pairing phase transforms by

\[
c_e^{\mathrm{target}}
=\frac{A_hA_{h'}}{|A_hA_{h'}|}c_e^{\mathrm{source}}.
\]

Transporting the source canonical core by \(f\) gives the same positive length vector and the required target numerical data. The inverse theorem and uniqueness of canonical cores identify its cap domains with the reconstructed target domains. The last displayed coordinate equation identifies the pairings as well. Hence every numerical morphism lifts to a full-cap morphism, and every full-cap morphism gives the required numerical morphism. Both functors keep \(f\) itself, so they are inverse on each Hom set. Identity maps are preserved, and composition is preserved because the derivative factors multiply under composition.

This proves the object and morphism claims in the inserted paragraph. In a presentation allowing changes of marking or frame, the equalities become the canonical identifications just calculated; no extra unproved categorical identification is needed.

## 4. Prescribed domains and subsequent arguments

For an externally prescribed domain \(D_l^*\), the inverse reconstruction gives the exact condition

\[
D_l(s(y,0))=D_l^*.
\]

Before restricting to equal lengths, the condition is \(D_l(s(y,d))=D_l^*\). These are the equations described by Corollary 2.3. Requiring a prescribed full domain imposes a condition on the reconstructed object; it does not contradict recovery from the complete admissible tuple. The one-coordinate projection that remembers only one external radius is a weaker map. The source-aware analysis supplies its concrete adverse control: on a component with at least two active flags, vary another radius inside the open component radius image while holding the selected external radius fixed; the inverse changes the length vector, and one-cap rigidity changes the full external domain. That calculation identifies the relevant forgetful operation and does not apply its failure to \(U\).

The supplementary paragraph's scope is explicit: it compares two presentations of **equal-length cap data** with retained normalization. Proposition 5.2 continues to state its geodesic-surface equivalence for a graph **without active external boundary**. The correction does not silently replace that surface category with a larger one.

I traced the later statements in the actual source:

- The unchanged isotopy sentence still invokes Theorem C's two cuts on a fixed labelled surface and their unequal tensors. Reconstruction from a specified equal-length numerical tuple does not identify those unequal tensors.
- Proposition 5.3 uses the pure mapping-class stabilizer, its upper-half-plane quotient, and compactification and universal-cover arguments. It does not use a claimed failure to reconstruct external caps.
- Section 6 uses bank charts, boundary regularity, the Cantor and fold examples, and the cited welding/removability results. Its arguments do not use the removed sentence or require any change from C18.
- Section 7's mathematical scope paragraph concerns unequal-length fibers, finite plumbing parameters, actual geodesic cuts, and the stated boundary hypotheses. It is consistent with the new inverse on the equal-length cap presentation.
- C19 accurately says that version three corrects the numerical reconstruction of full external caps by giving the inverse on objects and morphisms. The earlier sentence that version two left the mathematics unchanged remains confined to that version's history.

No proof relies on the removed denial of reconstruction. No new mathematical premise enters through C19.

## 5. Build and artifact verification

The actual current `records/BUILD_RESULT.json` was read. It records a build at **2026-12-07T09:09:19.437692+00:00**, three successful PDFLaTeX passes, no undefined references, no overfull vertical boxes, and one horizontal overfull warning of **1.46649 pt**. Its recorded source and PDF hashes match the actual files and the assigned hashes above. The page count is eighteen.

This reviewer did not rerun the build: the bounded task required checking its recorded outcome against the actual artifacts and performing a fresh visual review. The extant small horizontal warning does not obscure any text or formula in the rendered pages. Every page was viewed directly; the visual decision is not based on text extraction.

The final PDF was rendered once into a fresh empty directory with system Poppler:

`pdftoppm -r 150 -png <verified-final-PDF> /tmp/paper5_external_cap_final_visual_cuyww0k9/page`

All eighteen PNGs are 1241 × 1754 pixels. The render command exited zero without stderr. The exact command, tool version, image paths, SHA-256 hashes, and per-page observations are in the companion JSON. Each PNG was opened through `view_image` and examined at full-page scale. No contact-sheet-only or text-only substitution was used.

## 6. Per-page direct visual observations

| Page | Content actually inspected | Observation |
|---:|---|---|
| 1 | Title, date, abstract, Section 1 opening, squared-length equation, disclosure footnote | Title and abstract are readable; equation (1), the footnote rule, disclosure, and page number are separated and unclipped. |
| 2 | Full-cap definition, toric pairing and tensor, support domain, target coordinates, start of Theorem A | Symbols and subscripts are intact. Displays (2)–(7) fit; the theorem's final display remains clear above the footer. |
| 3 | Continuation of Theorem A; Theorems B and C | The continuation and theorem headings are distinct. Cubic fractions and cap parameters are legible, with no overlapping equation labels. |
| 4 | Credits, literature comparisons, proof overview | References and inline formulas render clearly; paragraphs and the proof-overview heading have consistent spacing. The overview continues normally onto page 5. |
| 5 | Radius inputs, Lemma 2.1, Proposition 2.2, minimization functional | The matrix and support expressions are readable. Equation (12) fits at the bottom with adequate separation from the page number. |
| 6 | Difference-slice proof and Theorem A proof | Dense proof text remains legible; inequalities, boundary derivative, and transpose notation are complete and unclipped. |
| 7 | Corollary 2.3; Section 3; plumbing comparison; Lemma 3.2 | Prescribed-domain wording is visible; the full tangent-tensor transformation fits on one line; theorem/proof boundaries are clear. |
| 8 | Analytic-family proof and pole-order lemma | Equation (14), the two-line Laurent display (15), and pole bounds are correctly spaced; no right-side label collision. |
| 9 | Matching calculation for Theorem B | Equations (16)–(19), the triangular system, and the cubic coefficient are all legible with aligned continuation lines. |
| 10 | Canonical coefficient; Section 4; balanced/unbalanced construction | Fractional coefficients, radius inverse, and gap inequality are clear. No clipping in the long comparison display. |
| 11 | Theorem C proof; Fermi metric; Example 4.2; Section 5 opening | The isotopy proof and metric display are readable; the new section and following proposition are separated consistently. |
| 12 | Nontoric-cut proof; Proposition 5.2 and proof; beginning of C18 | The no-external-boundary scope remains visible. C18 starts cleanly, and the displayed \(y_e,y_l,c_e\) definitions fit above the footer. |
| 13 | Main C18 reconstruction paragraph; Proposition 5.3; Section 6 opening | The full inverse \(s(y,0)\), \(2\pi\sqrt{s_h(y,0)}\), pairing equation, Hom-set claim, and prescribed-domain equation render correctly. The transition to Proposition 5.3 is clear. |
| 14 | Proposition 6.1 and localization proof | Integral bounds, inverse-absolute-continuity calculation, and composition formulas are legible; dense text has no collisions or clipping. |
| 15 | Cantor example; fold example; Proposition 6.4 | Fractions, the piecewise fold, and citations are intact. The theorem statement finishes cleanly before its proof on page 16. |
| 16 | Welding proof, final scope, method and record statements | Long prose and the workbench URL remain within the page; section heading, paragraph structure, and footer are clear. |
| 17 | Version-two history, corrected C19 version-three sentence, references 1–13 | C19 explicitly names the reconstruction correction and fits without clipping. References and URLs remain readable. |
| 18 | References 14–22, including radius-domain and sewing inputs | Final references, accents, mathematical names, and URLs are legible; the final page has normal trailing whitespace and a clear page number. |

**Visual result:** all eighteen actual final pages passed. No missing glyph, obscured formula, overlapping block, clipped line, malformed reference, or pagination failure was observed.

## 7. Final referee conclusion

C18 repairs the demonstrated false denial by specifying the actual inverse of the complete admissible numerical data and proving its behavior on conformal component maps. The normalized squared length, tangent radius, phase, frame changes, domain equations, and morphisms agree with the source definitions and Theorem A. C19 records that mathematical correction accurately.

The original closure, source, PDF, REVIEW, and supporting artifact hashes are preserved. This supplementary acceptance should be appended to that history, with C18 retained as a mathematical finding discovered during paper88 after the original paper5 closure. It should not be represented as a result that had already been found or checked at the original closure time.

The current exact source/PDF pair is ready for root adoption of this bounded repair. There are no additional findings, unresolved proof gaps in the replacement, or outstanding visual defects from this check. Earlier whole-paper audit limitations remain those of the preserved original review; this report does not silently remove them.
