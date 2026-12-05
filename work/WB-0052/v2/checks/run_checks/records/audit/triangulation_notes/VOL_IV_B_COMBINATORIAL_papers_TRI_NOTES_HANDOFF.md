# Cotes 79 and 85: historical source and notes handoff

**Checker:** GPT-6 Astra Pro. **Separate reasoning-effort setting:** not exposed. **Human check:** none. **Date:** 2 December 2026.

## 1. Outcome and scope

The requested reading is complete. I read all **52 notes and mathnotes files** in the 26 packets K79-01–K79-19 and K85-01–K85-07, including rereading the five mathnotes recorded as fully read by the earlier preparation worker. Thus the 47 outstanding files are closed, and all 52 have a full reading by this worker. I also read **43 individual primary transcription files in full** and reconciled the paper-relevant passages against **22 audit/doubt files at specified loci**. The manifest distinguishes full transcription reads from targeted apparatus reads.

This is a historical and mathematical-source reading, with one elementary counterexample derived below. It is **not** an independent reproof of T1–T4 or S1–S2, a new paper referee report, a fresh inspection of handwriting or scan images, or a certification of the earlier editors’ computation programs. I opened the statement-only TRI packet to identify the relevant claims. I did not open the TRI proof audit, the root’s TRI proofs, or the new triangulation manuscript. No new external-literature search was conducted in this notes task. The prior conformal referee and independent finite-ring checks are separate tasks and are not being counted again here.

The principal historical conclusions are these:

1. The primitive-vector construction uses the quotient by **global sign**, not by every unit. The level-12 base construction and its counts are already in the source framework.
2. The simultaneous-triangulation idea, the distinction between one-end transport and ordinary transport of structure, and the local power axioms are Grothendieck’s. The displayed uniform family indexed by integers coprime to 6 is not stated in the 52 notes/mathnotes read here. This last observation is restricted to that corpus; it is not a claim of novelty against the literature.
3. In the Section VIII numbering, To7 is an **additional surjectivity axiom**. It is not a formal consequence of local exponent operations.
4. The additive envelope at 79/83 is an explicit exactness question. Its relations range over **all basis pairs**, and additive reconstruction is separate from reconstruction of the module structure.
5. The distance condition at 79/189 concerns triangle existence. It does not subsume polygon links or strict isomorphism.
6. The live proof at 79/270 proves the pinned intersection $B\cap N=T$. Triple-product injectivity is an additional condition explicitly stated at 79/249(89), and it does not follow from 270(163a–d).
7. For the elementary-operation paper, the exact generation question is at 85/88. The operations and the finite-exponent reduction are already in the source; a theorem proving properness should credit the question there and specify its full/outer and topological scope.

Citations below use the archive’s cote and scan numbers. These are distinct from manuscript page numbers and archive sheet numbers. The 2026 dates in the reading apparatus date the editorial readings, not Grothendieck’s mathematical sheets.

## 2. Source credit for the new triangulation family

### 2.1 The correct vertex set and modular base

Equation (18) on cote 79, scan 8 defines $S_M=\widetilde S_M/\{\pm\mathrm{id}_M\}$. Scan 9 continues the proof that faces descend injectively and defines edges through basis pairs. The quotient is therefore by a common sign on a primitive vector. It is not the projective quotient by the full unit group. This matters at level 12: multiplication by 5 remains a nontrivial operation on the vertex set. Replacing the sign quotient by the all-unit quotient would change the object, its vertex count, and the homothety structure (Grothendieck, n.d.-a, scans 8–9, (18)–(20)).

The source’s modular theorem is stated at scan 24, (52). Scans 25–27 give the group orders, directed-edge torsor, face count, and genus. With $N'=|\mathrm{SL}_2(\mathbb Z/n)/\{\pm I\}|$, the live final formulas are

\[
V=N'/n,\qquad E=N'/2,\qquad F=N'/3,
\qquad g=1+\frac{N'}2\left(\frac16-\frac1n\right).
\]

The corrected final denominators and genus formula supersede crossed drafts on scan 26. At $n=12$, these give $48,288,192$ and genus 25. Those numbers, and the underlying modular/Farey construction, belong in the historical and classical background. The extension to the uniform simultaneous covers, the exact group calculations for that family, and the kernel statement require their own checked proofs and literature comparison (Grothendieck, n.d.-a, scans 24–27, (52)–(66)).

Scan 31 marks the reduction surjectivity assertion and the canonical identification for verification. The margin is live, not a cancelled concern. A paper can use the appropriate modern result or supply its own proof, but should not say this particular source passage completed that proof (Grothendieck, n.d.-a, scan 31, (76)).

### 2.2 Local contours and the full surface condition

At scans 15–17, neighbors of a vertex represented by $x$ are identified with the affine line $x\wedge y=e_M$. Adjacent points in its contour differ by $\pm x$, so connected components have the form $y+\Lambda_0x$, where $\Lambda_0$ is the image of the integers. This is the source of the prime-subring restriction for connected contours. It does not assert that the corresponding construction over an arbitrary ring has connected links (Grothendieck, n.d.-a, scans 15–17, (35)–(41)).

The notes contain a finite $\mathbb F_9$ control with three triangular components in each link, and an $\mathbb F_3$ tetrahedral control. I read those reports but did not rerun their programs in this task. They belong in the inventory as prior editorial computations. They should not be recorded as this worker’s independent finite certification.

Scan 164 explicitly distinguishes regularity of a graph with homotheties from regularity of the associated polyhedron. Its surface test retains both exactly two common neighbors of an edge and connected local contours; strict regularity asks for transitivity on frames. These are different obligations. In the new family, local link cycles, clique-face equality, global connectedness, faithfulness, and full automorphism groups should remain separately proved assertions (Grothendieck, n.d.-a, scan 164, (19) and following discussion).

### 2.3 The Section VIII axioms and the power action

The axiom numbers change during the manuscript. The safe reference is **Section VIII, scans 130–144**:

| Source locus | Role |
|---|---|
| 130, To1–To2 | Connected triangular surface and recovery of faces as all graph 3-cliques |
| 131–132, To3 | Commutativity/group structure of admissible one-end transporters |
| 133, To4 | Centrality of the transporter group in the family automorphism group |
| 137/139, To5 | Common finite vertex order |
| 140, To6 | A single unit exponent modulo sign for each transporter, uniformly at every vertex |
| 143, To7 | Surjectivity onto the unit group modulo sign |
| 144, To8 | Regularity and orientability |

Earlier scan 128 uses a different To7 for centrality. A bare citation to “To7” therefore risks identifying the wrong condition. Scan 133 calls the structures satisfying To1–To4 “précongruentielles symplectiques”; the later arithmetic conditions are additions (Grothendieck, n.d.-a, Section VIII).

The uniform quantifier in To6 is especially clear: the existential exponent precedes the universal vertex quantifier. The source then imposes To7 as a new axiom after asking whether local power constructions globally produce polyhedra, notably at valences 7, 8, and 10. Consequently the new level-12 family should be described as **verifying** the uniform power and surjectivity properties. A construction at level 12 does not settle those general questions, classify all such surfaces, or prove a minimal-genus statement (Grothendieck, n.d.-a, scans 140–144, (33)–(39)).

Scan 132 expressly distinguishes the arithmetic action on the family from transporting a graph by applying a permutation to both endpoints. The latter introduces the square character. The notes’ modulo-8 control illustrates why that character may lose information. The ordinary union, or image of a coproduct, is also needed when forming global edges from local star contributions: the literal coproduct at 141(36) counts labelled contributions and may contain duplicates as edges.

### 2.4 Orientation is revisited later

The question about common orientation characters raised at scans 120–121 is not simply left unresolved throughout the manuscript. Scans 150–151 return to it and give an argument in the regular axiomatic setting, using the local polygon rotations and a preceding abelianization discussion. Scan 151 expressly concludes equality of the orientation characters. The mod-8 draft on scan 150 is crossed; the live argument uses mod 4 and concludes that the character in question is trivial (Grothendieck, n.d.-a, scans 150–151, (55)–(58)).

This is a source-status correction, not a new certification of every ingredient in that old argument. If the new paper supplies a proof for its family, it should acknowledge this later source argument and retain its actual hypotheses rather than presenting the earlier question as universally unresolved.

## 3. The three auxiliary loci

### 3.1 Additive envelope: scan 83

The source proposes the quotient of the free abelian group on primitive vectors by

\[
[x+y]-[x]-[y]\quad\text{when }x,y\text{ form a basis},
\qquad [-x]+[x].
\]

The determinant condition is that $x\wedge y$ is a unit generator of $\det M$. There is no restriction to a fixed gauge or to determinant $+1$ or $\pm1$. The source then says that exactness remains to be shown and isolates $\ker p=\operatorname{im}i$. Thus a proved envelope result completes a specifically posed question. It is not merely a reproof of a theorem already established on this sheet (Grothendieck, n.d.-a, scan 83, (23)–(24)).

The next paragraph separates the additive extension from linearity: commuting with the action of units yields commutation with all scalars when the units additively generate the ring. A result about the additive presentation alone must not silently acquire this stronger module-reconstruction conclusion.

The audit/witness record resolves the marginal word as “complétant,” replacing an earlier doubtful “contenant.” The description of the enveloping object still has several possible noun readings. Neither uncertainty affects the displayed relations or the explicit open exactness statement. This check compares the supplied transcription and apparatus; it is not my own fresh handwriting inspection.

### 3.2 Homothety, strictness, and distance: scans 184–189

Scan 184 defines the reciprocal one-end edge condition

\[
\{s,t\}\in A_0\iff\{\lambda s,\lambda^{-1}t\}\in A_0.
\]

The live margin says that its automatic validity is unknown. A centralizer element is therefore not credited by the source with satisfying this condition merely from its centralizer membership (Grothendieck, n.d.-a, scan 184, (17)–(18)).

Scan 186’s second equation (25) defines the twisted graph, and the adjoining strictness condition compares it with the original graph. The comparison subscript remains palaeographically ambiguous between 0 and lambda in the supplied apparatus. A modern mathematical statement must define the intended non-tautological comparison explicitly. Scan 187’s margin then makes the logical distinction clear: equality of the underlying stars does not itself ensure that the graph induced on a star is a polygon (Grothendieck, n.d.-a, scans 186–187).

Scan 188(30) separates two requirements: every transformed star is a combinatorial polygon, and every transformed edge lies in a star. Scan 189 translates the latter into a common-neighbor condition and the displayed length-at-most-3 criterion. Thus the distance criterion concerns triangles. It does not by itself establish connected polygon links or an isomorphism with the original triangulation. Exceptional assertions about distance 0 and the octahedral distance-2 case also have their own scope; they are not a blanket classification derived from the distance bound (Grothendieck, n.d.-a, scans 188–189, (30)–(32)).

The apparatus records three relevant textual defects: a likely $U_1/U_0$ slip in the normalizer condition on scan 186; a vertex quantifier written with $A_0$ instead of (S); and the switch between labels a) and b) around the transposition arrow on scan 188. They should be explained as corrected mathematical wording, not silently reported as settled handwriting readings.

### 3.3 Pinned subgroups: scans 245, 248–249, and 270

Scan 245 corrects its own reconstruction statement: a marked oriented edge does not automatically specify a unique endpoint interchanger. One must include the interchanger or its class modulo the directed-edge stabilizer. The core-free condition for a faithful coset action is separate from triviality of the directed-edge stabilizer. The latter supplies uniqueness and the involution condition in the stated situation (Grothendieck, n.d.-a, scan 245, (76)–(80)).

At scan 270(163a), the direction is **$T_H$ normalizes $U_0$**. In the live part of (163c), $N_H/H$ is the documented denominator slip for $N_H/T_H$. The short proof of (164) is live. If an outside-coset involution $\sigma$ belonged to $B=T U_0$, it would normalize $U_0$; hence $U_1=U_0$, and the trivial intersection condition would force $U_0=1$, so $B=T$, a contradiction. The longer exponent-two alternative beneath this proof is deleted and should not be treated as an unresolved live branch (Grothendieck, n.d.-a, scan 270, (163)–(165)).

The low index in the short proof remains doubtful as a reading of $U_0$ or $U_1$. Both fit the equality used by the argument. This is different from the clear normalization direction and the documented quotient slip.

The stronger condition $B\cap U_1=1$, equivalently the relevant ordered-product injectivity under the other assumptions, belongs at **248(88) and 249(89)**. It is linked there to faithful action on the family of graph structures. In 249(89c) the map $U_0\times T\times U_1\to H$ is expressly required to be injective. It is not supplied by the later 270a–d list alone.

Here is a fresh direct counterexample to that stronger inference. Let

\[
H=D_8=\langle r,s\mid r^4=s^2=1,\ srs=r^{-1}\rangle,
\quad T=\langle r^2\rangle,\quad U_0=\langle s\rangle,
\quad \sigma=rs,\quad N=\langle r^2,rs\rangle.
\]

Then $T$ is central, $T\cap U_0=1$, and $N$ is a Klein four group containing $T$ with index 2. Its two elements outside $T$ are involutions. Conjugation by $\sigma$ sends $s$ to $r^2s$, so $U_1=\langle r^2s\rangle$ and $U_0\cap U_1=1$. Thus the four listed conditions hold. Also

\[
B=TU_0=\{1,r^2,s,r^2s\},\qquad B\cap N=T.
\]

But $U_1\subset B$. The ordered-product map has eight input triples and image contained in the four-element group $B$, so it is not injective. The coset action on $H/U_0$ is faithful: the core is contained in the intersection of $U_0$ with its distinct conjugate $U_1$, hence is trivial. Thus adding coset-action faithfulness alone does not remove this example.

This refutes an inference from the four subgroup conditions to the stronger product condition. It does not claim that every possible geometric interpretation of 270(163) is false: the faithful action on the family of graph structures is exactly the additional issue distinguished earlier in the manuscript.

## 4. Elementary operations: historical leads for the separate paper

The following primary passages and their apparatus have been checked directly in this task:

| Locus | Historical content and status |
|---|---|
| 85/83 | Product-one triples, generating triples, the free rank-two group and its profinite completion, and inner/outer actions |
| 85/84 | Powering any selected two generators; the relation determines the third |
| 85/85 | Conjugation by permutations, the elementary subgroup, and the asserted semidirect splitting |
| 85/86 | Free-product kernel identification by the universal property |
| 85/87 | Additional commutation relations and presentation maps; injectivity and surjectivity are questions; profinite category explicitly allowed |
| 85/88 | Explicit question whether the elementary subgroup equals the whole automorphism group, and analogous variants |
| 85/89 | Discrete and profinite elementary actions agree on exponent-6 quotients |
| 85/90 | Counts 96 raw tetrahedral generating triples, 8 inner classes, 4 full-automorphism classes; faithful finite permutation images are requested |
| 85/91 | General exponent $N$ reduction, with $N=6,12,30$ for $A_4,S_4,A_5$ |

The source notation fluctuates between $\Pi,\Omega,\Gamma$. In particular, places describing homomorphisms from the free group sometimes write the automorphism-group letter. A paper should fix one convention and identify these as notation slips where necessary.

The repeated $h_2$ in the second forced-generator formula on scan 84 was confirmed as the written reading in the prior audit. For powers of $h_1,h_2$, the product-one relation instead forces $h_2^{-\varepsilon'}h_1^{-\varepsilon}$. That is a mathematical correction to a recorded reading, not a new handwriting resolution by this worker.

A properness theorem should credit the direct question at scan 88 and explicitly distinguish full automorphisms from outer automorphisms and a closed subgroup from an abstract generated subgroup. A finite quotient obstruction can answer a closed-generation question, but that is a mathematical argument to be supplied by the separate proof. The source’s finite-exponent reduction is an input idea already present on scans 89–91. The numbers 96, 8, and 4 do not themselves determine the finite permutation image asked for on scan 90. No statement equating elementary and Nielsen orbits is proved in these passages (Grothendieck, n.d.-b, scans 83–91).

## 5. Remaining inventory and classification boundaries

The 90 curated inventory rows cover every packet and assign an intended destination or a reason to remain in the notes. They include the arbitrary-ring reconstruction questions, gauge and quasigauge distinctions, exceptional octahedral calculations, relative torsors, the finite projective-group work, and the subgroup-lattice exercises. The 861-row item index preserves the location and evidence role of individual editorial records. **861 is not a count of distinct theorems**: it includes repeated summaries, questions, calculation continuations, and correction records.

Several source developments must not be collapsed into completed classification claims:

- The gauge-torsor/transitivity proposal at 79/213–214 is marked false in the source itself. Freeness and transitivity are different assertions.
- The full group chosen to act, a subgroup $H$ used for a homogeneous presentation, and the faithful permutation image are distinct data. The source sometimes explicitly postpones faithfulness.
- Characteristic-2 actual-vector incidence, sign-quotient incidence, and a single determinant-type surface are different constructions.
- The characteristic-zero nine-type discussion at 85/76–81 is a classification sketch with existence/uniqueness steps and a pentagram case requiring work. It is not an all-ring classification proof.
- Scan 85/68 writes 44 preliminary hyperpolygon cases. The editorial recount finds 43 visible entries with doubling, while recovering the weighted total 180. The diagnosis of a manuscript counting error is less certain than the arithmetic recount. These numbers differ in scope from the 45 Schwartz triple classes and the nine geometric model types.
- The notes report corrections to subgroup counts for $S_5$ and the order-eight dihedral group. Those are prior editorial computations, not programs rerun in this task.

The dated university notices reused among cote 79’s last sheets do not date the mathematical writing. Personal names appearing in those administrative notices are not mathematical citations. The packets’ vague references to a formulaire and the uncertain “Serre–Hopf” wording do not identify a publication that can carry a paper’s proof. Likewise, the spelling “Schwartz/Schwarz” is a transcription issue; it does not by itself establish a bibliographic attribution.

## 6. Exact limitations and release condition

The source-reading gate assigned to this worker is closed. There is no outstanding notes/mathnotes file in the specified 52-file set. The remaining limitations are explicit:

1. **Handwriting:** all primary checks here are against supplied transcriptions and the prior readers’ doubt/change/witness records. I did not inspect the original handwritten images afresh.
2. **Apparatus scope:** the 22 audit/doubt files were read at the listed loci, not in their entirety. Repeated formula registers were omitted in some audit sections where the complete primary transcription had already been read; the manifest records this.
3. **Proof scope:** T1–T4 and S1–S2 are not certified by this historical reading. The prior independent finite-ring task and its rerun remain separate evidence.
4. **Literature:** the notes corpus establishes source credit and source status, not novelty against all published work. The exact-kernel comparison in the statement packet with genus-one isogeny subgroups requires the author’s primary-literature check.
5. **Residual textual uncertainty:** the enveloping-object noun at 79/83, the strictness comparison subscript at 79/186, the low index in 79/270’s short proof, and the closure wording at 85/88 remain as specified above. The mathematical formulation must be explicit where those readings could matter.
6. **Prior computations:** an editorial note saying “I enumerated” describes the earlier reader’s work. Such rows are labelled prior computations read, not independent computations performed now.

The delivered exporter only converts the derived inventory JSON into three TSV files. It performs no mathematical computation and reads no paper proof. Its empty-folder replay uses just that delivered script and JSON and compares the TSV outputs byte for byte. The replay record accompanies the exports.

## 7. Files and references

Files in this directory:

- `VOL_IV_B_COMBINATORIAL_papers_TRI_NOTES_READING_MANIFEST.json`: all 52 full file reads, 43 full primary transcription reads, 22 targeted apparatus-file reads, source hashes and scope.
- `VOL_IV_B_COMBINATORIAL_papers_TRI_NOTES_INVENTORY_DATA.json`: derived index, curated judgments and 22 reconciliations.
- `VOL_IV_B_COMBINATORIAL_papers_TRI_NOTE_ITEMS.tsv`: detailed editorial-item index.
- `VOL_IV_B_COMBINATORIAL_papers_TRI_NOTE_ONLY_INVENTORY.tsv`: 90 curated disposition rows, including items proposed for the papers and those retained only in inventory.
- `VOL_IV_B_COMBINATORIAL_papers_TRI_SOURCE_RECONCILIATION.tsv`: 22 exact source/apparatus reconciliations.
- `VOL_IV_B_COMBINATORIAL_papers_export_triangulation_notes.py`: standard-library exporter.
- `VOL_IV_B_COMBINATORIAL_papers_TRI_NOTES_REPLAY.json`: empty-folder replay result and output hashes.

**Archival references.**

Grothendieck, A. (n.d.-a). *Mathematical notes, cote 79* [Unpublished manuscript; supplied transcription of record]. Citations by scan and displayed equation as specified above. Authorship follows the supplied corpus attribution; no date is inferred from reused printed sheets.

Grothendieck, A. (n.d.-b). *Mathematical notes, cote 85* [Unpublished manuscript; supplied transcription of record]. Citations by scan as specified above.

*Editorial reading packets K79-01–K79-19 and K85-01–K85-07*. (2026). Notes, mathematical notes, audits, and doubt/witness records in the supplied corpus. They are evidence about source readings and earlier editorial work; they are not primary publications proving the new paper’s theorems.
