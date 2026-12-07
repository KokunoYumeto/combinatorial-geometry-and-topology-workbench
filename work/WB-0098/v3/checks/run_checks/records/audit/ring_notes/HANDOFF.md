# Ring-notes handoff: cotes 70, 72, 78 and 83

**Frozen targeted audit by GPT-6 Astra Pro, 2 December 2026.** A separate reasoning-effort setting is not exposed. This is a historical and mathematical preparation audit, not an uninvolved referee report. All 78 indexed notes/mathnotes files for these four cotes were read in full: **129,965 words**. The previously frozen cote68 inventory is reused by reference rather than reread. The structured inventory has **649 rows**: cote70, 142; cote72, 247; cote78, 58; cote83, 202. Repeated source-ordered entries are explicitly cross-referenced and are not counted as new theorems.

The principal deliverables are `claim_inventory.tsv`, its JSON counterpart, `inventory_summary.json`, and the two full-reading manifests. The short working notes preserve the reasoning developed during the reading. The corrections below supersede any provisional wording in those working files. The inventory compares the exact source-item locators with the global ledger and with the three `from_the_notes` tables; absence of an exact path is never treated as proof of mathematical novelty.

## 1. Decisions needed before writing the ring paper

### Weak geometric axioms and stronger coefficient data

The primary transcription of **cote70 scans115–120** is the correct source for the weak point-line-plane problem. Scan116 explicitly requires affine dimension **greater than three**. Scans118–119 ask whether the natural quotient-to-figure surjections are bijective, and scan119 says that a negative answer would require a stronger definition. This is a genuine historical question. A three-dimensional counterexample illustrates the defect, but a counterexample satisfying the literal dimension condition must also be supplied. The first paper's higher-dimensional example is therefore substantive rather than cosmetic.

The fixed-flag equations and strong freeness conditions in cote72 are a different set of hypotheses. Their normal-form theorem must not be used to classify every configuration satisfying the weaker incidence axioms without a proved comparison. In particular, independent vectors over a ring need not form a direct summand, and a pointwise dimension count does not establish a relative hyperplane or a free flag.

### Faithful polygons and descent

**Cote78 scans047–049** explicitly raise an unpinned descent/gerbe question and hope for models over the indicated integral bases. The tame case is treated as evident; the wild cases are questioned again, and an attempted construction is canceled. By contrast, **scans115–117** assert formulas for the pinned coefficient rings. Their overlap in base rings does not identify these two moduli problems.

Consequently, a finite-etale descent obstruction answers a separate issue from a faithful-fiber representing locus. Both deserve clear statements. Full closure over the coefficient ring and exact order in every geometric fiber must remain separate conditions. Scan028's proposed shortened divisor test misses double covers, including orders six and eight. The characteristic-two square is already explicitly recognized on scan117; the later scan120 summary drops that exception. Its correction should not be advertised as a discovery absent from the source.

### Forms and their geometric role

The all-rank invariant quadratic polynomial, continuant formulas, centre locus, and exact affine/projective smoothness loci are useful body propositions. Their hypotheses must distinguish the full affine polynomial, its homogeneous part, its polar bilinear form, and its projective homogenization. In characteristic two, the polar matrix can have a radical while the quadratic form remains nonsingular in the appropriate sense. The source itself changes “affine” to “projectively” on cote72 scan075; this records an additional radius condition rather than a stylistic change.

The finite-centre chart uses a unit continuant ρ. Its normalized rank-one module of invariant forms does not extend automatically across ρ=0: the notes contain an explicit rank-two boundary example. The D0/L0 distinction also matters. The source's final request for a norm-one section of D0 conflicts with an isotropic pin line, while scan076 explicitly allows that isotropic case.

The rank-three split Clifford calculation, Stiefel–Whitney classes, Brauer classes, and universal-form cohomology belong to the geometry-of-forms/cohomology series. They do not prove the affine-incidence theorem. The inventory retains their individual observations, including the omitted Kummer unit class of 2 in one proposed basis and the explicitly conjectural independence of degree-two products.

## 2. Exact Hua credit

The directly checked primary article is Hua's *Énoncés des notes de travail de Grothendieck démontrés en Lean 4, et questions ouvertes*, version 3. Use theorem numbers, since page numbers in provisional correspondence can drift. In the inspected local text, Theorem42.1 begins on printed p209; Theorem66.1 is p338; Theorems68.1–68.2 are p347, 68.3–68.6 begin on p348, and 68.7 is p349. No Lean execution was performed in this audit.

| Result used by the ring paper | Precise prior scope | Addition requiring its own proof |
|---|---|---|
| Polygon closure | Hua Theorem42.1 proves the closure/orbit/fixed-point equivalence over every commutative ring, including zero divisors, by a Bezout identity. Counterexample42.2 corrects the wrong tentative coefficient. | Faithful-fiber locus, exact positive-characteristic order analysis, finite-type obstruction, and unpinned descent. |
| Strip polygons | The unnumbered theorem following42.2 includes both the unimodular strip and improper branch over nonzero rings of positive characteristic, including the characteristic-two square. | A general classification or a different moduli functor. |
| Integral icosahedron | The unnumbered results in §66 prove distinct vertices, no three collinear, no extra vertex in a face plane, and generated group order120 over every nonzero golden-ring algebra, including characteristic2, characteristic5 and nonreduced algebras. | Full abstract/incidence automorphism identification, edge-orbit identification, all nine models, and any claimed comparison of realization functors. |
| Icosahedral quadratic polynomial | Example66.2 gives uniqueness up to scale, invariance, discriminants and the characteristic-five singularity. | An all-rank formula with its precise smoothness loci. |
| Universal reflection matrices | Theorem66.3 gives all-rank formulas, involutivity, distant commutation and adjacent orders3,4,5. Theorem66.4 gives the all-ring cyclic-matrix divisibility criterion and the characteristic-zero exact cyclotomic criterion. | Passing from arbitrary geometric realizations to this normal form; the general wild exact-order classification. |
| Linear centralizer | Theorem68.1 proves the functorial linear centralizer and unit conditions. | Its projective group-scheme form, fppf lifting argument and global descent, if used. |
| Field invariant subspaces | Theorems68.2–68.3 give the field classification and irreducibility condition. | Exact coincidence counts and the sharper characteristic-two bound, if included. |
| Pinned normal form | Theorems68.4–68.5 give the basis equivalence and rigid classification by 2n+1 parameters. | Identification with a weaker incidence definition. |
| Strong freeness and local pins | Theorem68.6 extends to independent direct summands and gives a weak-independence counterexample; 68.7 gives the local-ring criterion, including residue field F2. | Arbitrary-base gluing and an asserted categorical equivalence with projective objects. |

**Irreducibility attribution correction.** The current primary transcription of cote72 scan083 explicitly includes both ρ≠0 and βi≠0. The crossed-out sentence on scan081 does too. Hua distinguishes a different clause that omits ρ, but the article's comparison must not be summarized as saying that Grothendieck never stated the centre condition. The provisional blanket claim in `working_cote72.md` is superseded by this correction and the corresponding inventory row.

## 3. Characteristic two and five: three distinct prior results

### Characteristic-two matrices

The published **§66 does not contain the F4 matrix description**. It contains the integral golden model and its characteristic-two antipodal translation. However, Hua's public **cote83 modernization, §I, archival pp2–15**, already describes

\[
S=\{U\in M_2(\mathbf F_4):\operatorname{tr}U=1,\ \det U=\alpha\},
\qquad \alpha^2+\alpha+1=0.
\]

There are twelve matrices. Conjugation by PSL2(F4)=PGL2(F4) acts transitively; U↦U+I is antipodism. The trace-product values α and α+1 give complementary edge/coedge graphs, each with30 edges and20 triangular faces. The convention detU=t+1 is the same after setting α=t+1. Credit both Grothendieck's cote83 sheets and Hua's modernization, rather than describing this as new because it is absent from §66.

### Characteristic-five directions of the integral model

Hua **Theorem66.1** already gives the centred integral icosahedron at α=2: twelve isotropic vertices and their doubles exhaust the24 nonzero isotropic vectors, the six vertex directions are the conic points, and the six vertex, fifteen edge and ten face directions exhaust P2(F5). The orthogonality and tangent-count refinements are explicitly credited to the edition. The primary source is cote70 **scan079, archival p78**; this scan/folio shift should be recorded in the citation.

### The complementary pair and the six-set triangle partition

Hua's **cote83 modernization, §VI, archival pp52–60**, already supplies the determinant graphs on

\[
(\mathbf F_5^2\setminus\{0\})/\{\pm1\},
\]

with edge determinants ±1 and ±2. The full pair group is GL2(F5)/{±I}, of order240; its antipodal quotient is PGL2(F5), of order120. These groups must not be conflated. The twelve vertices project to six directions. The twenty triangles of each graph project to ten three-element subsets of those six directions, and complementation exchanges the two ten-element collections.

An **original finite control** written for this audit verifies the last partition as well as the edge/triangle counts and the F4 matrix counts. It imports no old script, manuscript formula, saved output, or external computation. Its successful result is `finite_controls.json`; this is current finite verification, not a new claim of priority for the known models. It is not a substitute for an integral identification map if the paper claims one.

Primary cote83 scans053–054 also distinguish the identifications on vertices, faces and edges. In particular, scan054 corrects the edge construction by choosing an orientation. Do not claim a canonical unoriented-edge bijection from the preceding trial. The order-four orientation quotient is initially marked provisional and later given a concrete group model.

## 4. Additional notes retained and routed

The late cote83 notes contain substantial mathematics outside this paper. The inventory preserves the full trace-pairing correction in characteristic two; failure of norm plus ordinary volume to recover multiplication there; the missing term −4cc′c″ in the triple-trace product, already corrected by Hua; the distinction between an identity and an arbitrary-base invariant-ring presentation; the generic orientation-field objection to the proposed rank16; the integral parity obstruction in the cube's face-to-edge sum map; and its constant two-torsion kernel.

The λ-extension notes also distinguish a chosen splitting from an intrinsic object. The shear β↦β+λc shows that invertibility of one coordinate β is not an invariant of the unpinned extension. Coherence, unit and descent questions are retained as questions where they are not proved. Universal quadratic algebras and their Azumaya criterion already have substantial Hua prior credit; the intrinsic torsor/category comparison remains separate.

The scalar continuant and quadratic identities are analyzed as identities over a universal integral polynomial ring before specialization. Finite tests are useful negative controls but do not prove arbitrary rank. Saved Smith-normal-form computations, old field enumerations, and old adjoint examples were **not rerun** in this audit. Their rows say so explicitly. No saved result is promoted to a current check.

## 5. Evidence, role and packaging

The direct primary transcription checks cover the relied-on weak axioms and questions in70/115–123, the integral characteristic-five direction sheet70/079, polygon descent78/047–049, the pinned polynomial formulas and wild corrections78/113–120, the relevant invariant-form and irreducibility clauses72/073–076 and081–083, and the complementary-pair discussion83/053–063. Doubt/change-log tables were consulted for the specific contested membership signs, numeric labels and orientation passages. A matrix calculation is never represented as resolving uncertain ink.

All original introductions were read only to identify source cotes and main statements. The old long first-reading note necessarily exposed its own finite adjoint examples; that exposure is recorded. **No new adjoint proof audit was inspected**, and its proof details were not sent to root during root's independent derivation. This checker has authored supporting arguments and therefore is not suitable as a fresh uninvolved referee for those arguments.

**Packaging event.** A downloaded Hua TeX source was mistakenly placed at `audit/ring_notes/hua83.modern.tex` from13:44:19 UTC until14:21 UTC on2 December. It existed at checkpoint03's13:55 creation. Root was immediately informed, preserved that checkpoint under the user's no-overwrite instruction, and disclosed the issue. The source now resides only at `external/ring_notes/hua83.modern.tex`, an inspection path **outside the deliverables**. The deliverable directory keeps its URL, retrieval time, hash and locators, not the external source. Subsequent packaging must exclude the earlier source member and every external-source hash; no earlier checkpoint should be changed.

### References and primary locators

Grothendieck, A. (n.d.). *Réalisations géométriques de structures combinatoires; related notes on regular figures, polygons, icosahedra and rank-four Azumaya algebras* [Unpublished manuscripts, cotes70,72,78,83]. Archives Grothendieck, Université de Montpellier. Primary scan locators are specified above; dates on reused printed leaves do not date the mathematical writing.

Hua, M. (2026). *Énoncés des notes de travail de Grothendieck démontrés en Lean4, et questions ouvertes* (Version3). https://hexagonmath.org/2611.00125v3

Hua, M. (2026). *[Icosaèdres, bi-icosaèdres et algèbres d'Azumaya de rang4]: Lecture modernisée du dossier83* [TeX source, inspected2 December2026]. Grothendieck project. https://github.com/Commutator-IO/grothendieck-project/blob/main/transcripts/83/83.modern.tex. The inspected snapshot hash is recorded in `hua83_retrieval.json`; the external source itself is not a delivered resource.
