# Uninvolved mathematical referee report: profinite elementary operations

**Referee instance:** `historical/root/operations_referee`, GPT-6 Astra Pro.  
**Review date and literature cutoff:** 2 December 2026.  
**Manuscript:** *Grothendieck’s elementary operations: continuum index and the tetrahedral action*.  
**Initial PDF:** 16 pages, SHA-256 `aa57f7f29edc6f11ea29003b63685318275d1dc9d731329695020343221e273f`.  
**Final PDF:** 17 pages, SHA-256 `68086d9254207ae703e1e3dbee131e7bcef2108b1d48d057df435ce55ddef958`. Every final page was rendered and individually displayed.  
**Final disposition:** Accept. All three objections have been resolved; the exact scope and final file hashes are recorded below and in the final manifest.

## 1. Disposition

The two principal theorems are mathematically correct. In particular, the
new identification of the elementary tetrahedral image as

\[
I(\mathbb F_3^2;\mathbb F_2)\rtimes\operatorname{AGL}_2(\mathbb F_3)
\]

is supported by a complete abstract-group argument, including an explicit
normalizer splitting and a valid cocycle calculation. Its order is 110592.
The full profinite image has order 995328, and the index is nine. The proof
does not infer an isomorphism from a matching numerical order.

I found no substantive mathematical error in the original candidate. I
raised three minor revisions: give the exact uniform finite-exponent scope,
remove an ambiguity in the word “full,” and cite a directly relevant older
result establishing Nielsen transitivity for A4. The parent adopted all three. I read the revised arguments, attribution,
and production statement and inspected every page of the final 17-page
PDF. The exact responses and final disposition are in §7 and the addendum.
No mathematical, attribution, or typesetting objection remains open.

## 2. Independence, exposure, and freeze

I did not author any part of the candidate manuscript or the new structural
proof. Before seeing its proof, I read only the parent's statement-only
extract. I independently reconstructed both principal theorems, wrote a
definition-based Python checker, ran it twice including once from an empty
working directory, and froze the derivation, program, output, and input
hashes. The freeze occurred at **2026-12-02T15:52:06.388977Z**.

The immutable blind record is
`VOL_IV_B_COMBINATORIAL_papers_operations_referee_blind_reconstruction.md`.
Its SHA-256 is
`c16180fb59661e4a159197f18d3a9350268ad08c448e8b80515cd1ae8dfda77a`.
The freeze manifest is
`VOL_IV_B_COMBINATORIAL_papers_operations_referee_BLIND_FREEZE.json`, with
SHA-256
`024a6ff41f1839946a4a5b1cfb64fe5c2d4200082953820659778156265266d4`.

Before that freeze I had no access to the manuscript, its inputs, its code,
the new author's proof memorandum, the root's independent proof, or a
previous referee report. My only external exposure was the standard-result
search documented in the blind record: Roman'kov non-finite-generation and
Gaschütz lifting, which were explicitly allowed inputs. The parent disclosed
the theorem statements and headline orders, not a proof.

After the freeze I opened every candidate TeX file, the original finite
checker, the build/deposit descriptions, selected authoring records, the
twelve relevant historical transcriptions, and the primary sources listed
in §6. I have still not used the root's independent derivation as evidence
for my proof. My reconstruction of the new tetrahedral structure is
independent of the manuscript's congruence-kernel and cocycle route: it
identifies the elementary image as the stabilizer of the commutator's
conjugacy orbit in the universal A4 quotient.

This is an AI mathematical referee report, not a human review or a formal
verification. The sources inspected and the sources not inspected are
distinguished below. Search silence is not evidence of priority.

## 3. Independent reconstruction and adversarial checks

### 3.1 The continuum indices

The three displayed operations generate the ordinary Nielsen operations,
so the discrete elementary subgroup is Aut(F2). This places the discrete
inner automorphisms in the elementary subgroup; closure then includes all
profinite inner automorphisms. The full and outer coset spaces therefore
coincide.

For a fixed prime p, the elementary image on the rank-two free pro-p
quotient is topologically finitely generated: only finitely many marked
bases are involved, and each unit group Zp* is topologically finitely
generated. At p=2 both -1 and 5 are needed; treating Z2* as procyclic would
be incorrect, but the manuscript does not do so. Gaschütz lifting makes
the reduction map from Aut(Fhat2) onto the full pro-p automorphism group
surjective. Roman'kov's theorem then excludes finite index for the
elementary image. Compact metrizability and homogeneity make every
infinite closed-subgroup coset space have cardinality continuum.

The separate index `[E:T]=2^aleph_0` follows from determinants: the closure
of the discrete image has only the two global determinants ±1, while unit
powers give every determinant in Zhat*. Closure of the integral
determinant-one subgroup, together with these unit diagonals, gives all
GL2(Zhat). The distinction between a global sign and independently chosen
local signs is maintained correctly.

The proof is genuinely a consequence of Roman'kov's theorem. I verified
the printed rank bound n≥2 on p. 728 of the English original, rather than
trusting its misleading OCR, which reads the rank as 9 in one place.
Roman'kov also explicitly uses “generators” topologically on p. 727.
Lubotzky's §7 allows profinite targets and states the same transitivity
consequence; the candidate's compactness and Hopfian argument supplies the
needed extension in full (Roman'kov, 1993, pp. 727–728, 732; Lubotzky, 2011,
pp. 25–27).

### 3.2 The group of order 256

The matrix set is closed under multiplication and has eight independent
binary coordinates. The normal subgroup D has four such coordinates and
zero products among its defining matrix units. The displayed conjugation
formula is correct, as is the quotient law giving H/D≅C4². For a generating
pair the E24 coefficient of its commutator is one, because it is the
nonzero determinant of the pair's images in F2².

The action on the other commutator coordinates is

\[
(d,g,e)\longmapsto(d+a,g+b,e+ag+bd+ab),
\]

which preserves e+dg and is transitive on each of its two fibers. The seed
commutators and the constructive generation of D are correct. Every fourth
power is central, and every odd power is either an element or its inverse
times a central factor. The word identities in Lemma 4.3 correctly compare
the commutators in all three retained peripheral bases. This verifies the
unit-power invariant in its full stated scope, rather than only for the
initial pair (x,y).

My independent checker constructed H directly from binary 5×5 matrices and
found two disjoint elementary orbits of size 12288. It also checked that no
simultaneous conjugate of the second seed lies in the first orbit. The
128-element simultaneous-conjugacy orbit is an independent finite check,
not an assumed property of the supplied witness. Gaschütz transitivity
then joins the seeds under the full profinite automorphism group.

### 3.3 The new tetrahedral structure

The affine description A4=F4⋊C3 gives eight nonzero multiplier labels. Each
label has twelve generating lifts, since commuting is one nonzero
F4-linear equation in two variables. These are precisely the eight free
inner orbits. The field automorphism negates the label, giving four
Aut(A4)-orbits and the four projective lines. The four triple types each
have 24 pairs.

The common quotient Q obtained from the four epimorphism kernels embeds
in A4⁴. Its multiplier quotient is T=F3², and its normal elementary abelian
subgroup V is the direct sum of the four inequivalent nontrivial
two-dimensional F2[T]-modules. The commutator has a nonzero component in
each one, so V is the full direct sum. Consequently

\[
Q\cong I\rtimes T,\qquad |Q|=2304,\qquad Z(Q)=1.
\]

Normalizer analysis gives a genuine split description

\[
\operatorname{Aut}(Q)
\cong I\rtimes\bigl(C_3^4\rtimes\operatorname{GL}_2(\mathbb F_3)\bigr).
\]

The action on C3⁴ includes the field automorphisms of its four F4 factors;
it is not merely the unsigned permutation action on four factors. The
candidate's discussion of the central matrix -I correctly handles this
point.

In my blind proof, identify the commutator with
`delta_0 + sum(delta_t)` in the augmentation ideal. This vector is fixed
by the natural linear group and is cyclic for T. Its conjugacy orbit has
nine elements. A diagonal centralizer element preserves that orbit
exactly when it comes from T. Therefore its orbit stabilizer is exactly
I⋊AGL2(F3). Discrete elementary operations preserve the commutator class
up to inversion, and inversion is trivial on V; they contain Inn(Q) and
surject onto GL2(F3). This proves equality with the stabilizer, not only
an inclusion.

The candidate uses a different valid route. Its level-three kernel lemma
needs no unquoted complete presentation of SL2(Z): the actual matrix
relations already bound the relevant quotient by 24, and reduction gives
the matching lower bound. The identity that the transvection cube equals
conjugation by `x^-1 y^3 x` is valid for both possible orders of the second
A4 generator. It identifies the kernel as Inn(Q). Finally, the potential
extension twist is a cocycle in W/T, and the central element -I acts as
-1. The displayed calculation makes this cocycle a coboundary. The
conjugation by a lift of -c has the correct sign and yields the specified
natural affine action on I.

Profinite Gaschütz lifting makes every automorphism of Q lift. The action
on its A4 epimorphisms is faithful by the intersection-of-kernels
definition. Thus the full image has order 256·81·48=995328 and the
elementary index is 81/9=9.

### 3.4 Controls and reproducibility

My checker is a self-contained Python standard-library program. Its input
groups are generated from permutation and matrix definitions. It does not
load a saved certificate, the author's script, a group library, a claimed
permutation representation, or a manuscript file. Its blind execution and
empty-directory replay had identical output.

Positive controls include a genuine elementary pair transformation and
conjugation by the universal x, which must already belong to the elementary
image. False controls reject the claims that this inner map enlarges the
image, that a repeated H generator generates H, that the two H seeds share
an elementary orbit, and that the universal commutator is central. A
separate domain-size control rejects deletion of a generating pair. The
single-coordinate diagonal automorphism supplies a genuine larger-image
control; it lies outside the elementary image and enlarges the generated
finite permutation group to order 995328.

After proof exposure, I separately read all 138 lines of the author's
program and replayed it using `python3 -I -S` from an empty directory. It
exited successfully, emitted no stderr, and reproduced the saved JSON.
That replay is targeted validation and is not relabeled as blind work.

## 4. Exhaustive manuscript coverage

The following ranges cover every line of the main file and every local
TeX input, including definitions, displayed formulas, proofs, prose
attribution, preamble, and bibliography. Blank separator lines are included
in the surrounding ranges. The initial text totaled 609 lines. The final seven TeX files total 621
lines. All amendments were read; the final attribution/provenance edits
and exact final file counts are checked separately in the addendum. File names below use the common
prefix `VOL_IV_B_COMBINATORIAL_papers_`.

| File and lines in the initial candidate | Material checked | Finding |
|---|---|---|
| `profinite_operations.tex`, 1–47 | Preamble, notation, theorem environments, title, abstract, contents | Consistent notation; abstract matches the proven results. |
| Same, 48–69 | Marked triple, signed permutations, reciprocal power maps, topology and closures | Correct; arbitrary pairs of distinct peripheral entries are bases. |
| Same, 70–95 | Theorem A and its finite witness | Reconstructed independently; correct. |
| Same, 96–123 | Augmentation-module action and Theorem B | Correct abstract structure and finite actions. |
| Same, 124–134 | Historical and current literature comparison | Supported by inspected primary passages; additional McCullough attribution requested. |
| Same, 135–143 | Proof overview | Every stated ingredient occurs and works in the proofs. |
| Same, 144–150 | Local inputs and document termination | All six local inputs opened; no hidden mathematical input omitted. |
| `operations_structure.tex`, 1–32 | Discrete generation, power subgroup, semidirect products, all inner automorphisms | RPR and CRP substitutions correct; mod-two kernel argument complete. |
| Same, 33–47 | Gaschütz and profinite lifting | Correct source-rank hypothesis, compactness, exact lifts, and Hopfian step. |
| Same, 48–54 | Infinite compact homogeneous coset spaces | Closedness, clopen separation, no isolated points, and continuum bound correct. |
| Same, 55–74 | Index, closed tame image, determinant comparison, full abelian image | Correct and avoids the false claim that the global elementary group is finitely generated. |
| Same, 75–78 | Every prime and metabelian extension | Valid with Roman'kov's theorem and characteristic quotient lifting. |
| `operations_witness.tex`, 1–49 | Matrix group, normal D, conjugation, C4² quotient, invariant, central fourth powers | Every displayed matrix/coordinate identity checked. |
| Same, 50–62 | Seed commutators and constructive generation | Correct; both seeds generate independently checked. |
| Same, 63–79 | All-basis power invariance and simultaneous conjugation | All five word identities valid; central-factor argument covers every unit. |
| Same, 80–89 | Closure, full-orbit lifting, supplementary enumeration | Continuity factorization correct; computed refinement reproduced. |
| `operations_tetrahedral.tex`, 1–26 | Affine A4 and counts | Necessary and sufficient generation criterion; counts and natural quotient actions correct. |
| Same, 27–62 | Four kernels, universal quotient, character projectors, augmentation module, center | Projectors act as claimed; Sylow complement and faithful module identification valid. |
| Same, 63–81 | Level-three congruence kernel | Finite quotient bound and reduction argument prove precisely the asserted normal closure. |
| Same, 82–105 | Inner kernel and transvection cube | Correct affine check in every A4 case; Nielsen inner-kernel input properly cited. |
| Same, 106–145 | Normalizer and splitting | Explicit section, W action, quotient cocycle, central involution, conjugation sign, and natural module action all correct. Heading refinement requested. |
| Same, 146–155 | Full profinite image and theorem completion | Lifting and faithful action yield exact order and index. Exponent-six argument valid. |
| `operations_relations.tex`, 1–37 | Abstract/profinite universal maps and missing relation | Word abab is reduced in the free product; D8 detects it profinitely; topology distinction is correct. |
| Same, 38–69 | Six involutions and historical formula corrections | All six formulas and the commuting subset checked; mod-three counterexample valid. |
| Same, 70–88 | Finite exponent reduction and table | Original implication correct but unnecessarily narrow; revised exact uniform scope independently checked. |
| `operations_closing.tex`, 1–13 | Scope, computation claims, production roles, provenance, rights statement | Mathematical scope accurate; historical and formal-verification limits explicit. Final referee metadata must reflect this report. |
| `operations_references.tex`, 1–36 | All bibliography entries and cited locators | Titles, dates, source types, and crucial locators checked at primary sources; McCullough addition requested. |

## 5. Typesetting and actual visual inspection

I rendered the initial PDF at 110 dpi and displayed **each of its sixteen
pages individually**. This was not a text-extraction-only check and not a
claim based on a montage. No missing mathematical glyphs, clipped text,
overlaps, unresolved cross-references, or intrusive margins were observed.
The author program and the text agree about the values appearing in the
tables. The final rebuilt 17-page PDF received a fresh complete page-by-page
inspection, recorded in the addendum; this initial inspection is retained
as a distinct historical record.

| Initial PDF page | Individually inspected content | Visual finding |
|---|---|---|
| 1 | Title, abstract, contents, opening section | Legible and consistently aligned; ample title spacing is acceptable. |
| 2 | Definitions, power maps, Theorem A, H matrix and seeds | Matrix, exponents, and equation numbers fit. |
| 3 | Augmentation ideal, Theorem B, historical comparison | Group notation and all three generating maps fit. |
| 4 | Literature continuation and proof overview | Citation wrapping and section transition clean. |
| 5 | Discrete generation and full Gaschütz proof | Long proof remains readable; no crowded display. |
| 6 | Coset lemma, index proof, beginning of prime-local remark | Formulas and proof heading clean; ordinary remark continuation acceptable. |
| 7 | Remark continuation, H structure and conjugation formula | Long conjugation formula remains within margins. |
| 8 | Seeds, invariant, finite-witness proof, computed refinement | Aligned word identities and proof endings clean. |
| 9 | Affine A4, counts, beginning of universal quotient | End-of-page equation continues intelligibly on p. 10. |
| 10 | Universal quotient and level-three kernel | Character projector, matrix display, and triangle-group argument legible. |
| 11 | Kernel proof and first half of splitting | Inner word and field-scalar formulas clean. |
| 12 | Cocycle, full image corollary, theorem completion, next section | Cocycles, exact orders, and section transitions clean. |
| 13 | Universal free-product relation and six-involution table | Table fits; statement continuation on p. 14 is acceptable. |
| 14 | Involution proof, forced-product correction, exponent proposition/table | Both tables and all displays legible. |
| 15 | Scope, checks, method, and rights paragraph | URLs wrap without clipping; no unresolved production tokens. |
| 16 | References | All entries and URLs legible; no collisions. |

## 6. Primary-literature and credit audit

The search was performed on 2 December 2026, including recent searches for
free profinite automorphisms, elementary powers, Nielsen equivalence,
tetrahedral operation groups, the two image orders, and tame terminology.
Results included the project's own public versions and AI mirrors; these
were recognized as prior project provenance and were not treated as
independent corroboration. Unrelated polynomial-automorphism and binary
tetrahedral material was excluded. A recent higher-rank Nielsen-equivalence
preprint appeared in search but was not used for a rank-two claim.

| Primary source | Freshly inspected scope | Audit conclusion and limit |
|---|---|---|
| Roman'kov (1993) | English printed pp. 727–728 and 732; actual p. 728 image | Topological meaning and every-prime rank≥2 statements verified. The deep theorem is a permitted external input; I did not re-prove its intermediate ring-theoretic argument. |
| Lubotzky (2011), arXiv v2 | §7, pp. 25–27 | Finite Gaschütz requires d at least the source rank; profinite targets and automorphism transitivity are explicit. The manuscript's proof has the correct scope. |
| Satoh (2012), arXiv v3 | §2.2, pp. 4–5, including basis-image table and Theorem 2.1 | Nielsen generators in rank≥2 agree with the manuscript's substitutions. This is a cited exposition of the classical result, not a novelty attribution. |
| Jones (1985) | §§3 and 5–6, printed pp. 47–53; bibliography end checked | Map operations and oriented-hypermap operations have different universal groups. The manuscript distinguishes S3 from GL2(Z) correctly. |
| Jones (2013), arXiv v1 | First Example 3.3 p. 4 and §§5–7, especially pp. 7–11 | Hall's count of four A4 target-automorphism classes, universal quotients, Nielsen/T2 distinctions, and Higman's commutator criterion are correctly attributed. I do not attribute the new split structure to this source. |
| Jones, Streit, and Wolfart (2010) | Publisher metadata; accessible author PDF, §2 definition across pp. 7–8 | Independent powers are explicitly the generalized Wilson operations. This fresh full-text access improves the author's earlier access boundary; no Galois compatibility is inferred. |
| Bux, Ershov, and Rapinchuk (2011) | Published primary PDF, pp. 327–329 | The corollary gives injectivity of the completed Aut(F2) map, hence the identification of the closed discrete image. Context only; no extra hypothesis imported into the index proof. |
| Minamide and Tsujimura (2025) | Publisher introduction, Corollary 1.2 and its stated hypotheses | Rank≥2 and the case of all primes give strong indecomposability for both Aut and Out. The source does not establish elementary generation and is not used as though it did. |
| Hua (2026), version 3 | Actual PDF title page and §62, especially printed p. 320 | The cited PDF title is accurate despite a different landing-page title. Its explicit exclusion of source pp. 82–97 supports the stated scope comparison. No audit of its complete Lean corpus is claimed. |
| McCullough (2005) | Author PDF first-page date and Lemma 2.1 with proof, p. 4 | Nielsen transitivity for A4 and S4 is prior work. A direct citation was requested to make the distinction from the present faithful-image determination explicit. |
| Grothendieck, cote 85 | Complete provided transcriptions of scans 083–094 | The questions, historical counts, exponent reduction, and two mathematical corrections are consistent with the transcriptions. I did not perform a fresh palaeographic inspection of the twelve original scan images. |
| Earlier project paper, Hexagon 2612.00006v2 (2026) | Public indexed metadata/text and local source lines 59–85, 190–210, 239–277, 289–329, 365–386 | Theorem A contains the continuum-index and order-256 witness assertions; Proposition 5.1 gives the numerical tetrahedral images. The final paper explicitly identifies itself as the next version and states what is inherited and strengthened. Direct web open failed, but current search retrieval and the supplied public-source snapshot support the comparison. Earlier author/referee claims are recorded provenance, not validation inherited by this report. |

The universal quotient method is already standard, and the counts 96, 8,
and 4 are historical. The new proof concerns the precise faithful image,
its module action, and the comparison with the full profinite image. The
paper appropriately declines a priority claim for the explicit witness or
the structural theorem. The exact uniform exponent classification added
during this review is an elementary scope sharpening, not a claimed new
number-theoretic result.

### References used in this review

Bux, K.-U., Ershov, M. V., & Rapinchuk, A. S. (2011). The congruence subgroup
property for Aut F2: A group-theoretic proof of Asada's theorem. *Groups,
Geometry, and Dynamics, 5*(2), 327–353. https://doi.org/10.4171/GGD/130

Grothendieck, A. (n.d.). *Notes on Schwarz systems and elementary operations*
[Unpublished manuscript, cote 85, scans 083–094; descriptive title].
Archives Grothendieck, Université de Montpellier.
https://grothendieck.umontpellier.fr/85.pdf

*Grothendieck’s elementary operations do not generate all profinite automorphisms*.
(2026). Hexagon:2612.00006v2. https://hexagonmath.org/2612.00006v2

Hua, M. (2026). *Énoncés des notes de travail de Grothendieck démontrés en
Lean 4, et questions ouvertes* (Version 3) [AI-assisted edition and
mathematical commentary]. https://hexagonmath.org/2611.00125v3

Jones, G. A. (1985). Operations on maps and hypermaps. *Séminaire
Lotharingien de Combinatoire, 13*, Article B13h, 45–55.
https://www.mat.univie.ac.at/~slc/s/sc13jones.pdf

Jones, G. A. (2013). *Regular dessins with a given automorphism group*
[Preprint, version 1]. arXiv. https://arxiv.org/abs/1309.5219

Jones, G. A., Streit, M., & Wolfart, J. (2010). Wilson's map operations on
regular dessins and cyclotomic fields of definition. *Proceedings of the
London Mathematical Society, 100*(2), 510–532.
https://doi.org/10.1112/plms/pdp033

Lubotzky, A. (2011). Dynamics of Aut(Fn) actions on group presentations and
representations. In B. Farb & D. Fisher (Eds.), *Geometry, rigidity, and
group actions* (pp. 609–643). University of Chicago Press.
https://arxiv.org/abs/1109.0155 (Review locators refer to arXiv version 2.)

McCullough, D. (2005, June 14). *Exceptional subgroups of SL(2,F)*
[Unpublished manuscript]. University of Oklahoma.
https://math.ou.edu/~dmccullough/research/pdffiles/exceptional.pdf

Minamide, A., & Tsujimura, S. (2025). Strong indecomposability of the outer
automorphism groups of nonabelian free profinite groups. *Journal of Group
Theory, 28*(6), 1453–1476. https://doi.org/10.1515/jgth-2024-0153

Roman'kov, V. A. (1993). Infinite generation of automorphism groups of free
pro-p groups. *Siberian Mathematical Journal, 34*(4), 727–732.
https://doi.org/10.1007/BF00975176

Satoh, T. (2012). *First cohomology groups of the automorphism group of a
free group with coefficients in the abelianization of the IA-automorphism
group* [Preprint, version 3]. arXiv. https://arxiv.org/abs/0901.0589

## 7. Objections, response slots, and resolution

### OR-1 — Exact uniform exponent scope

**Severity:** Minor mathematical scope refinement; the original implication
was correct.  
**Exact original place:** `operations_relations.tex`, Proposition 6.4,
lines 71–75, initial PDF p. 14.  
**Objection:** “n divides six” unnecessarily omits exponent four. The
strongest uniform statement is equality for every finite target of exponent
dividing n if and only if `n in {1,2,3,4,6}`.  
**Required response slot:** State whether the exact uniform claim is adopted
and identify its proof.  
**Parent response received:** Adopted. The amended statement uses the five
integers, proves that all units are ±1 exactly in those cases, and uses
`C_n^2` with determinant u≠±1 to prove necessity.  
**Referee verification:** The amended lines 72–77 were read in full. The
totient classification, unit lift, determinant obstruction, and unchanged
characteristic-quotient argument are correct.  
**Disposition:** Resolved mathematically; final rendering checked in addendum.

### OR-2 — Ambiguous use of “full”

**Severity:** Minor terminology.  
**Exact original place:** `operations_tetrahedral.tex`, line 106, subsection
5.4 heading, initial PDF p. 11.  
**Objection:** “Splitting the full tetrahedral image” names L, the elementary
image, while “full profinite image” soon afterwards means the larger group
of order 995328.  
**Required response slot:** Rename the heading to identify L unambiguously.  
**Parent response received:** Changed to “Splitting the elementary
tetrahedral image.”  
**Referee verification:** The wording is appropriate and does not change any
proof.  
**Disposition:** Resolved; final rendering checked in addendum.

### OR-3 — Direct attribution for known A4 Nielsen transitivity

**Severity:** Minor literature comparison.  
**Exact original place:** `profinite_operations.tex`, §1.1, original line 133,
initial PDF p. 4, and the bibliography.  
**Objection:** McCullough's Lemma 2.1 (2005, p. 4) proves that all generating
pairs of A4, and of S4, are Nielsen equivalent. Citing it directly would
distinguish that older transitivity fact from the present determination of
the faithful operation group. The theorem statements were not falsely
claiming novelty, but the comparison can be made more precise.  
**Required response slot:** Add a primary citation and the distinction, or
state a reasoned alternative disposition.  
**Parent response received:** Added the direct citation to Lemma 2.1, p. 4,
in the literature comparison, distinguished transitivity from the faithful
image and full-image comparison, and added the dated APA bibliography entry.
The parent also independently opened the primary passage.  
**Referee verification:** Author PDF date, statement, and proof were read;
the amended main-file line 135 and references lines 29–30 were then checked
in source and in final PDF pp. 4 and 17. No theorem in the candidate depends
on this citation.  
**Disposition:** Resolved.

### Administrative final-freeze slot

The final deposit must identify this referee as uninvolved in the candidate
proof, record the blind structural reconstruction and its freeze hashes,
and name the exact PDF reviewed after the amendments. The older root
reconstruction should retain its original exposure boundary; it must not
be retroactively relabeled as a structural reproof. The final hashes and
provenance response are entered in the addendum below.

## 8. Final-disposition addendum

**Final mathematical disposition: ACCEPT.** The exact accepted PDF has
17 pages and SHA-256
`68086d9254207ae703e1e3dbee131e7bcef2108b1d48d057df435ce55ddef958`.
The report applies to this file and the seven final TeX files hashed in
`VOL_IV_B_COMBINATORIAL_papers_operations_referee_FINAL_MANIFEST.json`.
It does not certify later unreviewed changes.

### Final amendments and scope

I read the amended Proposition 6.4 in full and checked the exact uniform
classification `n∈{1,2,3,4,6}`, including n=1, exponent four, and the
`C_n²` determinant obstruction for every excluded n. The revised heading
identifies the elementary image. The McCullough citation and bibliography
entry are correct. These close OR-1, OR-2, and OR-3 respectively.

The parent additionally made the own-prior-work relation explicit: this
paper is the next version of Hexagon 2612.00006v2. I checked the relevant
prior public statements and source passages. The inherited continuum
index, finite witness, universal relations, and numerical images are
properly separated from the present augmentation-module identification,
conceptual proof, full-image index-nine comparison, and precise comparison
with the closed discrete image. This is a provenance comparison, not
independent mathematical corroboration from the earlier project paper.

The revised abstract and method paragraph describe same-model independent
reconstruction and an uninvolved referee. The root's older reconstruction
retains its stated boundary: it did not include the new structural proof.
This referee's separately frozen reconstruction does include that proof.
Neither the paper nor this report claims human or formal verification.
The workbench and record macros were checked in actual PDF text and link
annotations; they expand to the intended full GitHub addresses.

All changed lines in the final main file, closing input, references input,
exponent proposition, and splitting heading were reread. The exact final
file lengths are:

| Final TeX file, with common prefix omitted | Lines |
|---|---:|
| `profinite_operations.tex` | 154 |
| `operations_structure.tex` | 78 |
| `operations_witness.tex` | 89 |
| `operations_tetrahedral.tex` | 155 |
| `operations_relations.tex` | 90 |
| `operations_closing.tex` | 13 |
| `operations_references.tex` | 42 |
| **Total** | **621** |

### Final page-by-page visual record

Every page was rendered separately by Poppler at 110 dpi and actually
displayed for inspection. The per-page image hashes and observations are
recorded in
`VOL_IV_B_COMBINATORIAL_papers_operations_referee_final_visual_record.json`.
No clipping, overlap, missing mathematical glyph, unresolved reference,
or obstructive page break was observed. Ordinary proof continuations
across pages do not obscure the argument.

| Final PDF page | Individually inspected material | Finding |
|---|---|---|
| 1 | Revised title, abstract, contents, opening section | Clean title wrapping; abstract, contents, and text all fit. |
| 2 | Definitions, power maps, Theorem A, H matrix and seeds | All mathematical displays and labels fit. |
| 3 | Augmentation ideal, Theorem B, historical comparison | Exact orders, three maps, and module notation legible. |
| 4 | Updated literature, McCullough citation, own-prior-version paragraph, proof overview | Citations and added paragraphs wrap cleanly; overview starts as indexed. |
| 5 | Overview continuation, discrete generation, Gaschütz proof | Displayed substitutions and proof text clean. |
| 6 | Gaschütz completion, coset lemma, index and determinant proof | All indices, units, and arrows legible; continuation natural. |
| 7 | Full abelian image, prime-local remark, H structure and conjugation | Long conjugation formula fits within margins. |
| 8 | H invariant, fourth powers, seed proof, all-basis invariance | Word identities and proof endings clean. |
| 9 | Finite-witness conclusion, affine A4, three finite sets | Exact counts and affine law legible. |
| 10 | Common quotient and character projectors; level-three lemma statement | Equations fit; statement/proof page split remains clear. |
| 11 | Level-three proof, inner kernel, transvection cube | Matrices and fixed-inner-word calculation clean. |
| 12 | Renamed elementary-image subsection, normalizer, cocycle, full-image corollary | Semidirect products, cocycle identities, and order 995328 all fit. |
| 13 | Full-image proof, Theorem B completion, universal relation | Profinite-product notation and reduced-word proof legible. |
| 14 | Relation completion, six-involution table and proof, historical correction | Table aligned; long word formulas fit. |
| 15 | Sharp exponent proposition, exponent table, scope and checks | New if-and-only-if statement and necessity proof clear; table fits. |
| 16 | Checks continuation, method/attribution, rights/records, first references | Production boundaries and full record URL readable; hyperlinks resolve to full addresses. |
| 17 | Remaining references, including McCullough | All entries and URLs fit without collisions. |

The final LaTeX log reports 17 pages and contains no warning, unresolved
reference, overfull-box, or underfull-box diagnostic. The parent's report
of three clean passes was not substituted for this direct log and visual
inspection.

### Final records and administrative boundary

The four blind-freeze artifacts remain unchanged. The author-script replay
is explicitly post-exposure. The final manifest records the accepted PDF,
all seven TeX files, the final log, original checker and output, all own
report/checker/visual artifacts, and the exact boundary of external-source
inspection. The source programs replay without undeclared local inputs;
the independent checker needs only Python's standard library.

The existing `checks/AUTHORING_MANIFEST.json` was an earlier dated
16-page authoring freeze and still described the fresh referee as pending
when read. It must remain a historical record or receive an explicitly
dated successor; it is not the final PDF's verification manifest. The
parent was notified and owns the final deposit and author-response update.
This administrative task does not leave a mathematical objection open.
The present referee does not modify the manuscript, global records, or
authoring manifest.


## Continuation response — 3 December 2026

The full historical report above retains its original date and exposure scope. The supplement letter was separately examined in `REVIEWS/E_IVB_SCHWARZ_V2/REVIEW.md`, with item-level verdicts, exact source checks, successor changes and a complete posted-text diff. The current paper incorporates those accepted changes. Its current title/abstract/credit metadata and all rendered pages were checked in this continuation; current source/PDF hashes are in the adjacent continuation or3December review record. No human check is claimed.
