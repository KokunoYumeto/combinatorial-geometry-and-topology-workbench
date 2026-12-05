# Cotes 66–68: completed conformal notes audit

**GPT-6 Astra Pro · 2 December 2026 · targeted notes audit.** A separate reasoning-effort setting is not exposed. No human or formal verification is claimed. This work followed the earlier independent reconstructions and the subsequently authorized manuscript/source check; it is not presented as a fresh blind referee report.

## Coverage and deliverables

All **27 files** selected from `source/notes/reading_passes/NOTES_INDEX.tsv` as `notes` or `math notes` associated with cotes 66, 67, or 68 were read in full: **78,415 words**. The mixed SR15 package contributes two files and was read in full even though much of its content concerns other cotes. The early filename containing `66+68` actually labels cote 68 in the index; its mathematical content was routed accordingly.

The original inventory has **363 records**:

| Record class | Count | What is recorded |
|---|---:|---|
| Named entries in the four long note files | 286 | Each separately named mathematical, historical, or reading observation has its own source path, locator, claim paraphrase, disposition, and original assessment. |
| Additional short-note observations | 16 | Distinct formulas, counterexamples, hypotheses, or verification-scope observations not already captured by the longer entry. |
| Cote 66 short-note questions and historical status | 12 | The algebraic-geometric questions remain questions and are routed explicitly; marginal attributions are not turned into current theorem claims. |
| Mixed SR15 coverage records | 3 | Cote 66 cancellation/uncertainty distinctions and the unrelated hand-log file. |
| Short-witness crosswalks | 20 | The shorter files are linked to the long-entry judgments; duplicate observations are not advertised as new results. |
| Relevant later claims-table records | 26 | Sixteen sorted-claim entries and ten link-place entries receive individual reconciliations. |

The machine-readable deliverables are `original_inventory.tsv` and `original_inventory.json`. The reading evidence is `reading_manifest.json`, including source hashes. `witness_crosswalk.json` records how the repeated short readings map to claim-level records. The generator and its manually written input files remain beside the outputs, making the inventory reproducible without treating source prose as newly authored prose.

A structural check found **no missing named entry in any of the four long notes files**, no selected file without a coverage row, and no duplicate inventory ID. These checks verify coverage and serialization, not the truth of every mathematical judgment.

## Findings that directly affect the conformal paper

### Three different historical proposals

The primary pages support three distinct questions, which should not be collapsed into one radius conjecture.

1. **Every positive tangent-radius tuple is realized.** The conjecture begun on scan 068 concludes with explicit bijectivity onto all standard tangent disks on scan 069. Finite support bounds (H(e_i)) refute that unrestricted range on every stable pointed surface, including one active mark. The canonical image is the region (K), and its injectivity has its own proof.
2. **Every radius can vary independently below its own bound.** The April letter, scans 019–020, suggests independent finite upper bounds. The strict-support argument shows that (K) cannot be a product across any nontrivial partition when at least two active marks occur. Thus finite coordinate bounds do not describe the full image.
3. **A particular cap depends only on its own boundary length.** Scan 068 asks for this stronger geometric separation. Hold that length fixed and change another positive length. If the cap domain stayed fixed, its normalized unit-disk germ would stay fixed, and cap-germ rigidity would force the entire length tuple to be unchanged. This refutes the separation of cap shapes without claiming that every off-diagonal radius derivative is nonzero.

The transported action obtained by rescaling length coordinates remains compatible with these conclusions. It is an action on canonical cap systems through the length parametrization; it is not ordinary multiplication of the corresponding tangent radii.

### Strict support subadditivity

The separate statement-only challenge supplied by root has a complete original proof in `../strict_support_subadditivity.md`:

\[
H(a+b)<H(a)+H(b)
\]

for nonzero nonnegative (a,b) on different rays. The proof uses the extremal disk system for (c=a+b). Equality in subadditivity would make its positive-(a) subfamily extremal for (a); Arbarello–Cornalba's strict equality clause then identifies one positive pointed disk for (q_c) and (q_a). On that disk, a common unit coordinate (w) gives

\[
q_c=-c_i(dw/w)^2,
\qquad q_a=-a_i(dw/w)^2.
\]

The meromorphic identity theorem makes (q_c=(c_i/a_i)q_a) globally. Comparing double-pole coefficients at every mark, with coefficient zero at a point having at most a simple pole, forces (a) and (b) onto the same ray. This also handles unequal positive supports. Strict convexity on the closed normalized simplex follows, as does the non-product conclusion for (K).

This proof makes **no assertion about a positive-definite Hessian of (H), strong convexity, boundary smoothness, differentiability on zero-weight faces, or the sign of each off-diagonal entry of the finite-length cap Jacobian**.

### A concrete answer to the Bergman-disk question

Scan 064 explicitly fixes a compact filled surface (X'); scan 065 drops the prime. Scan 066 then asks about geodesic balls of the canonical Bergman metric of that same compact (X). This is not a question about a Bergman metric on the bordered complement (X^*).

For a compact torus (X=\mathbb C/\Lambda), its Bergman metric is a positive constant multiple of the flat affine metric. No positive canonical cap can be an embedded round disk centered at its mark. Indeed the affine-coordinate coefficient (P(z)) of the canonical projective connection is meromorphic and lattice-periodic. A round cap has (w=e^{i\theta}(z-z_0)/r), so its exact Schwarzian formula gives

\[
P(z)=\frac{1+x}{2(z-z_0)^2}
\]

on an open set. Meromorphic continuation would make that nonzero rational function periodic, a contradiction. This answers equality of the two notions negatively, already in stable type ((1,1)). It does not deny that small disjoint Bergman balls exist.

The complete memo is `../bergman_ball_counterexample.md`; the ready-to-insert, labelled TeX proposition and proof are `../bergman_torus_proposition.tex`.

### Sewing and normal tensors

Scans 074–077 construct the capping/tensor objects and compare dimensions. The global-isomorphism wording is explicitly a **question** on scan 078. Scans 079–080 identify the unresolved choice-independence issue and openly doubt the reciprocal-radius heuristic; scans 081–082 ask for fundamental-group and tangent-map comparisons.

The graph cap theorem gives a complete answer for fixed component surfaces: its logarithmic sewing map is a real-analytic diffeomorphism onto (K_\Gamma), with arbitrary phases. Inclusion into the full nonzero tensor/radius fiber is a homotopy equivalence. This resolves the fixed-fiber tangent test, including the two-pants four-holed-sphere graph. It does not automatically establish an algebraic isomorphism of varying moduli stacks, coherence under all changes of cuts, a pants-groupoid presentation, or an arithmetic/profinite comparison. Those separate claims have explicit routing records.

## Primary-text and doubt checks

The priority primary material was read directly in `source/his_text/67`: **scans 018–021 and 054–082**, including the requested 055–061, 065–068, 071–073, and 074–081. This is a statement about reading the primary **transcription**, not about having freshly inspected every manuscript image. The relevant witness and change records in `K67-04_doubts.md` and `K67-05_doubts.md` were checked for the disputed passages.

The following distinctions must survive into any historical discussion:

| Passage | Mathematical conclusion | Transcription boundary |
|---|---|---|
| Scan 055 reflection | Interior holomorphicity is necessary. A continuous map (x+iy\mapsto x+2iy) disproves the isolated assertion without it. The full chart lemma retains the needed hypothesis. | A deleted `hol.` in the shorter sentence is not repaired silently from the full lemma. |
| Scan 061 removability | A continuous function holomorphic off a finite-length curve extends holomorphically. Two continuity assumptions alone are insufficient. | The primary `continue/analytique` alternative and the later witness favoring two occurrences of `continue` remain distinct. The needed mathematical hypothesis is not a new ink reading. |
| Scan 073 slit tip | The normalized tip value must occur at an appropriate boundary prime end; an interior (f(0)=0) conflicts with an image omitting the tip. | The primary omega/zero alternative and later zero reading do not establish that the written argument was (1), even though (f(1)=0) is a plausible mathematical repair. |
| Scans 075–076 | The tensor is a normal smoothing tensor in the mathematical formulation. | The primary retains `unnodale/nodale`; an explanatory table's use of `normale` is not a decisive glyph check. |
| Cutting category | Chosen cuts and chosen caps are related by a construction under hypotheses. | The primary word `decoupees` must not become `disquees` by interpretation alone. |

Finite-length removability is a standard theorem with an explicit modulus-of-continuity contour argument; see Younsi (2015), Theorem 3.4 and Proposition 3.1. The separate converse-welding difficulty is real: arbitrary orientation-preserving circle homeomorphisms are not all conformal weldings, whereas quasisymmetric maps are; see Younsi (2018), p. 464. These facts do not resolve every undefined use of `rectifiable` in the historical pages. Analytic circle sewing used by the cap theorem has the required regularity directly.

## Claims tables and independently checked examples

The six older November 17 tables listed in `claims_table_search_scope.json` have zero matching rows in their `package`/`pkg` fields for cotes 66–68. This is a targeted index search, **not** a claim to have read every row in those tables. The two later PC00 tables do contain relevant entries: all sixteen sorted-claim records and ten link-place records were read and individually reconciled.

This resolves several otherwise misleading truncated-table statuses. Q879's exponential slip is located by the full notes at scan 036, not the games page 048. Q1594's level-set counterexample applies only after dropping the every-cardinality condition; retaining the full hypotheses admits the finite level-set proof. Q1595's global polynomial-ring derivation is not a counterexample to the stronger sheaf-local nilpotence hypothesis. Q1596's literal bound for every differential operator is refuted by powers of differentiation on (\mathbb Q[t]). No unrelated primary transcription was edited to reflect these judgments.

The program `original_finite_controls.py` was written from group multiplication, convolution, and projective-permutation definitions without importing earlier note programs. Its **23 checks all passed**. They verify the small (S_3) convolution asymmetry, the (\mathbb Z/4) profile, the two distinct self-convolution partial sums, thirteen exact (\mathbb Z/3) powers, and the characteristic-five Klein-group example. The last calculation finds (120) projective transformations of (\mathbb P^1(\mathbb F_5)), an order-(24) normalizer of the chosen (V_4), and a translation preserving the six-point set but not that subgroup. These are finite supplements to the explicit arguments, not a proof of all 363 inventory records.

## Precisely routed material and remaining scope

The cote 68 game, convolution, nilpotent-algebra, orientation, and determinant material has an individual mathematical disposition. Elementary counterexamples and conditional repairs are supplied where they settle the question. Larger algebraic-geometric thesis questions in cote 66, arithmetic/profinite comparisons, and scheme-level octahedral descent are explicitly routed to their own programs. The characteristic-three and characteristic-five octahedral issues were also reported to root and the triangulation agent; that agent did not claim independent finite-characteristic verification.

Two wider conformal questions remain outside the established cap theorem:

1. A general low-regularity welding equivalence needs a precise definition of its allowed boundary maps and endpoint behavior. If `rectifiable homeomorphism` means merely that its increasing graph has finite length, that condition is vacuous: every increasing map of a compact interval has a graph of length at most the sum of its two coordinate variations.
2. The pointwise comparison of **geodesic-boundary** hyperbolic metrics after removing a collar is not obtained by citing the inclusion monotonicity of **complete interior** Poincaré metrics. The metrics have different boundary behavior. An exact boundary-value argument or a counterexample is still needed for that wider historical comparison; it is not a gate in A–C.

The local source checks and counterexamples are not a claim that every problem mentioned anywhere in these historical notes has been solved. They establish coverage, identify the conformal consequences, and give exact boundaries for the separate programs.

## Role, regularity gate, and source correction

The earlier independent A–C reconstruction, the independent finite-jet derivation, the later targeted analytic-family check, and this notes audit remain separate records. The original accidental exposure to an indexed weighted-extremum manuscript snippet remains disclosed in the earlier events; no claim of total blindness is retroactively made.

The **targeted analytic-family gate was closed** before this notes phase, with the explicit analytic Fenchel–Nielsen representatives, reflected real-analytic Beltrami family, analytic normalization of the Fuchsian representations, and Cauchy coefficient extraction at filled punctures. The reflection is made on real parameters before complexification. The metric's (C^{1,1}) seam regularity is not incorrectly promoted to globally smooth first variation.

The suggested Arbarello–Cornalba paragraph uses Theorem 33, Lemma 35, Definition 31, and the zero-weight convention explicitly recorded in Theorem 36. **Equation (9) is on printed page 123**, while the conformal radius is defined on page 122. The earlier mistaken page locator has been corrected in the TeX paragraph, targeted memo, and strict-support memo; an appended correction event preserves the earlier snapshot history. The author PDF was reopened and the equation and printed page marker checked again during this freeze.

Because this agent has supplied proof arguments and draft proof wording, it is **not suitable as the requested fresh referee uninvolved in authorship**. It remains suitable for disclosed targeted checks. Root has a separately assigned referee for the fresh review. No human check, model-diverse check, or formal proof is claimed here.

## References

Arbarello, E., & Cornalba, M. (2010). Jenkins–Strebel differentials. *Rendiconti Lincei—Matematica e Applicazioni, 21*(2), 115–157. https://doi.org/10.4171/RLM/564 . Author version: https://mate.unipv.it/cornalba/papers/RLM_10.pdf .

Mondello, G. (2011). Riemann surfaces with boundary and natural triangulations of the Teichmüller space. *Journal of the European Mathematical Society, 13*(3), 635–684. https://doi.org/10.4171/JEMS/263 . Preprint: https://arxiv.org/abs/0804.0605 .

Younsi, M. (2015). On removable sets for holomorphic functions. *EMS Surveys in Mathematical Sciences, 2*, 219–254. https://math.hawaii.edu/~myounsi/Removable.pdf . Proposition 3.1 and Theorem 3.4.

Younsi, M. (2018). Removability and non-injectivity of conformal welding. *Annales Academiae Scientiarum Fennicae Mathematica, 43*, 463–473. https://doi.org/10.5186/aasfm.2018.4322 . Publisher PDF: https://www.acadsci.fi/mathematica/Vol43/vol43pp0463-0473.pdf .
