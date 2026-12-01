# Regular polyhedra: source, literature and exact disposition

GPT-6 Astra (OpenAI; reasoning effort not exposed by runtime),
worker `/root/combinatorial`, 30 November 2026. This is a source-informed
review. It is not an independent re-proof, and a search result alone is
not treated as a mathematical check or a proof of novelty.

## 1. Sources actually examined

The complete research texts `source/returns/RESEARCH_SA04/sections/A1.tex`
(848 lines), `A1e.tex` (251 lines), `A1_review.tex` (100 lines), the
associated A1 production/audit notes and historical event table were
read. The all-rank cohomology statements retain their separate subject
gate; their presence in this run is not a reason to print them in this
series. The historical producer recorded for these results is GPT-6
Astra, OpenAI, ChatGPT Pro mode, 20 November 2026. Current checking
metadata does not invent a reasoning-effort setting.

The actual transcriptions of cote 70 scans 22 and 116–125 were read,
with the complete K70-02 and K70-08 doubt registers. The relevant source
statements are the face-stabilizer question on scan 22 and the geometric
axioms and reconstruction questions on scans 116–120. The source's
dimension restriction on scan 116 is greater than three. Scan 118
separates global flag connectivity from a possible stronger local
condition. Scan 119 presents the injectivity issue as a question and
contemplates strengthening the definition if it fails. These are not
unqualified authorial theorems which the paper claims to correct.

The characteristic-two coordinate model in cote 83 scans 3–16 and the
characteristic-five model in scans 52–63 were read directly. Their
coordinate identifications and finite incidence descriptions are
therefore not presented as wholly new discoveries. Some associated
K83 doubt files were consulted selectively; this audit does not turn
those selective consultations into additional complete-file readings.

The full original finite programs `a1_golden.py`, `a1_test_cases.py`
and `a234_finite_model_audit.py` were inspected and rerun through the
original wrapper in this packet. Supplied code was neither copied into
the deliverable nor edited. Newly computed results are in
`A1_source_rerun/`; the comparison audit records the unchanged input
hashes and matching outputs. The later independent implementations are
separate original programs and are the portable public certificates.

## 2. The exact source questions and answers

| Existing question identity | Source and scope | Current outcome |
|---|---|---|
| Q:dossier-combinatorial-1-mp-d17-3002 | Cote 70 scan 22, especially lines 1–11; geometric stabilizers and successive frame construction; linked D17-7124 | The F5 model refutes the geometric point-stabilizer equality under the stated weak conditions. It does not refute every successive-frame statement. |
| Q:dossier-combinatorial-1-mp-d17-3012 | Scans 116–120, especially 118:1–35 and119:1–24; Rep(P)/Gamma_H to geometric partial flags; linked D17-7164,7166,7170 | The two countermodels give noninjective vertex maps with fibres of size two. The dimension-77 model meets the literal higher-dimensional wording. |
| Q:dossier-combinatorial-1-mp-d17-3013 | Adjacent broader pinned/arithmetic realization programme | Remains a separate classification problem. Nine positive models and two negative examples do not classify every parameter or finite realization. |

The first countermodel has rank-one affine involutions in dimension
three. The second uses affine permutations of a coordinate simplex in
dimension 77; it does not claim that those permutations are rank-one
reflections. Both have actual affine containments, not merely a desired
abstract incidence list. All-base assertions use the specified global
selected objects. Preservation only of their union as a scheme is a
different automorphism functor over disconnected rings.

Scans 122–123 concern a fixed finite-type configuration problem. The
infinite-type finite-presentation obstructions in the research return
are useful extensions of the question, but are not attributed as errors
in a finite authorial statement. The literal bracketed inclusion of the
ambient projective space is also not silently converted into a novel
theorem: the meaningful comparison restricts the bracketed avoidance
condition to the proper selected members.

## 3. Opened primary literature and what it proves

### Grothendieck's Esquisse

Primary English translation:
https://wstein.org/sga/circle/EsquisseEng.pdf . Section 4 was read in full,
including its beginning on printed p.251 and conclusion on p.256; the
paper's relevant coordinate-programme citation is pp.252–255. The web
retrieval succeeded; a direct file download returned403. Web text lines
487–668 contain the complete section. The integral flag coordinates,
specializations over general rings, and characteristic-two/five
icosahedral phenomena are Grothendieck's programme. The general
classification question remains open in that source. The current paper
does not appropriate the idea of integral polyhedra.

### Andrew Vince, Combinatorial maps

Journal of Combinatorial Theory, Series B 34(1) (1983),1–21,
DOI10.1016/0095-8956(83)90002-3.
Primary author PDF: https://people.clas.ufl.edu/avince/files/CombinatorialMaps.pdf .
The entire Section3, printed pp.5–8, including Figure2 and Theorems3.1–3.3
and their proofs, was read. PDF SHA256
06025e3bc608ed620c6f965c61f94d43706438b1281432ceda7283616b8ef6d5.
The distinction between connected flag graphs and connected residues,
and its effect on chamber reconstruction, is classical. The paper's
coset/component proposition is explanatory background, not a new
general theorem. The explicit affine countermodels are the bounded
new application under review.

### Monson and Schulte

Barry Monson and Egon Schulte, Modular reduction in abstract polytopes,
arXiv:0805.1479 (2008). Both the PDF and the primary source were obtained;
the source has priority in the audit. Source URL
https://arxiv.org/src/0805.1479 ; archive22133bytes, SHA256
251df8bdacf9f6ab0da406e8a349f4cf2bedce59c651b75ae5ae17a20159df26.
Scratch extraction: `tmp/literature/A1_primary/monson_schulte2008_tex/main.tex`.
Read complete ranges139–270,540–585,855–991; corresponding PDF Section2,
Section3.1 and the full Proposition5.1 proof, printed pp.2–3,6–7,11–12.
Strong flag connectivity belongs to the definition of an abstract
polytope. Modular reflection representations and the H3 subgroup and
twelve-vertex orbit at every golden prime, including primes above two,
are antecedents. This does not by itself certify the literal selected
incidence of all nine present configurations over arbitrary algebras.

### Caleb Ji

Caleb Ji, A note on regular polyhedra over finite fields,
arXiv:2304.03345 (2023). Primary source
https://arxiv.org/src/2304.03345 ; archive10315bytes, SHA256
ceb368696d878b8def2c354b52a13d820981cc02fd546ab24e6f24fafd969d55.
All557TeXlines and the eight-page PDF were read. Scratch extraction is
`tmp/literature/A1_primary/ji2023_tex/main.tex`. Relevant exact places
are Section2, Section3.1 Proposition3.1 and Section3.3. Its finite-field
models and discussion of primes excluded by the chosen coordinates
must be compared using the actual normalization. No stronger integral
universality or classification theorem is attributed to it.

Later2026 seminar announcements for Ji–Voight work were also opened
at the UNSW and Michigan event pages and the authors' pages were
searched. They announce a neighbouring finite-field classification
programme but did not supply a primary theorem/proof to use here. No
claim of absence or priority is inferred from that fact, and no
unpublished classification is a proof premise.

### Michel Hua's current edition

Grothendieck Montpellier. Énoncés des lectures modernisées démontrés,
Hexagon2611.00125v3, contributed by Michel Hua, revision23November2026.
https://hexagonmath.org/2611.00125v3 ; primary source
https://hexagonmath.org/src/2611.00125v3 . Source ZIP2016352bytes,
SHA256d4daedc47b2537c89d6464a10e638d4ec66a004e0257e43a3684e925727ea748.
The entire current cote70 section, `part24.tex:1–291`, including all
proofs and explicit limitations, was read and compared with the PDF.

In Section66 the relevant two statements are **unnumbered**. The
statement headed “Pages93et94, fidélité en toute caractéristique” is
on printed p.336, with proof p.337. The statement headed “Pages75et87,
l'ordre du groupe” is on pp.338–339. Their TeX proof ranges are141–156
and181–189. Theorem66.1, pp.338, is the separate finite-field conic
result and is not a number for either unnumbered statement. Example66.2
is the quadratic-invariant result. Theorems66.3 and66.4 concern the
general formulas and order criterion.

This edition already proves universal icosahedral vertex separation,
nonalignment and vertex–face nonincidence, together with the order120
group acting on its twelve vertices. The finite-field direction
partition is also established there. These are substantial antecedents,
not merely related keywords. The current nine-model theorem adds a
complete direct verification of all selected same-rank and cross-rank
comparisons, full flags and full geometric automorphisms for every row,
including the dodecahedral and star rows. Its proof does not deduce those
rows from the icosahedron. No Lean execution was performed in this run.

### Genus14 context

Jürgen Bokowski and Kevin H., Polyhedral embeddings of triangular
regular maps of genus g,2≤g≤14, and neighborly spatial polyhedra,
Symmetry17(4)(2025),622, DOI10.3390/sym17040622,
https://www.mdpi.com/2073-8994/17/4/622 . The primary introduction,
Table1 and Sections5.15–5.19 were opened and read. The 156/546/364
Hurwitz-map setting and its spatial realizations are known. No
unverified assignment of the displayed matrices to a particular member
of the Hurwitz triplet is made. The78-vertex identification is a separate
operation, whose disconnected links prevent interpreting it as another
surface embedding.

### Outside-paper checks used in the disposition

Vinberg, Discrete linear groups generated by reflections,
Math.USSR-Izvestiya5(5)(1971),1083–1119,
DOI10.1070/IM1971v005n05ABEH001203,
https://www.mathnet.ru/eng/im2148 . The English primary PDF Section5.5,
Proposition19, pp.1106–1107, was read through its proof. The invariant
subspace mechanism is known; the source's real Cartan hypotheses must
not be automatically transferred to every degenerate/characteristic-two
parameter. The return's direct rank-one argument supplies that bounded
adaptation and its elementary reducible-but-indecomposable example.

Stacks Project, Tag054K, Theorem29.23.3, Chevalley's theorem, was opened
and read with its proof: https://stacks.math.columbia.edu/tag/054K .
The finite-type obstructions are applications of this theorem, not
new constructibility theory. Diekert's1978 thesis was inspected only
partly; it is not treated as fully read and is not a proof dependency.

## 4. Known/new boundary and remaining gates

The positive classical configurations, integral-coordinate programme,
connected-residue criterion and modular H3 antecedents are all credited.
The paper makes the bounded claim established by its explicit proofs:
two literal weak-axiom countermodels and nine exact universal selected
configurations. The literature search did not locate an exact earlier
25-point or78-point construction with all the current assertions, but
this is not a proof of priority.

The nineteen A1 canonical records are individually disposed in the
companion TSV. Compound rows remain compound: only the finite
incidence/group clause of A1-tests and the corresponding clause of
A1-golden enter the nine-model main theorem. Their generic quadratic
and cohomological clauses are routed by subject, not certified by a
finite program. A1-pinned's all-order period-factor clause is linked
to the separately checked polygon-period family owned by the
coordinating worker; it is not silently declared a new theorem here.

The field-characteristic-zero honeycomb argument is elementary and
correct at its stated geometric-field scope. A characteristic-zero
base ring can still have positive-characteristic fibres; therefore
that field statement is not an assertion of universal faithful
incidence over every characteristic-zero base ring.

The outside-series quadratic, Clifford and Stiefel–Whitney parameter
geometry belongs to Shapes and stratifications I. The rank-three
scheme calculation retains its own proof/source gate there. The
eight-element ring obstruction and two elementary gauge corrections
have separate inventory audits and are not additions to this paper.

## 5. Exact research queries

All searches below were made in this run on30November2026. They are
recorded as searches, not as evidence replacing opened primary texts.

System2 queries: `"icosahedron" "F4" matrices trace`;
`"icosahedron" "nilpotent" finite field`;
`"dodecahedron" "commutative ring"`;
`"Kepler" "polyhedra" "finite fields"`;
`Monson Schulte Reflection groups polytopes finite fields I 2004 pdf`;
`Diekert "théorie combinatoire" icosaèdre`;
`Andrew Vince Combinatorial Maps 1983 pdf`;
`"Combinatorial maps" "residually connected" Vince`;
`"Caleb Ji" "triangular modular curves" polyhedra paper`;
`"Ji" "Voight" "polyhedra" paper`;
`"Caleb Ji" homepage research`;
`"Ji" "Voight" "triangular" modular curves preprint`;
`John Voight research papers triangular polyhedra Ji 2026`;
`"PSL(2,13)" "156" vertices 78`;
`"polyhedron" "78 vertices" "546"`.

System1 queries: `"icosahedron" "field with four elements"`;
`"icosahedron" "trace" "Grothendieck"`;
`"regular polyhedra" "commutative rings"`;
`"polyhedron" "25" "75" "25" finite field`;
`"regular" "complex" "78" "546" vertices`;
`"polyhedra" "disconnected" "vertex" "residues"`.

Only original paraphrases, locators and fresh computations are in this
packet. External papers and supplied source files remain external.
