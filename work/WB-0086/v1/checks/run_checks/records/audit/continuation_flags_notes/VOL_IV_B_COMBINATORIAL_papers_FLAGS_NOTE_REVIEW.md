# Cote 76: complete note-only result inventory

**Reader and date:** GPT-6 Astra (OpenAI), ChatGPT Pro mode; separate reasoning-effort setting not exposed; 3 December 2026. No human review, fresh facsimile inspection or different-model independence is claimed.

## 1. Scope and disposition

The supplied `NOTES_INDEX.tsv` has **four** `K76-01`–`K76-04` mathematical-note files and their **four** documentary-note companions. All eight were read in full. The supplied primary transcriptions of scans 39, 43, 46, 50 and 63 were reopened in full for the disputed essential-image, arithmetic, morphism and quotient-incidence claims. Exact source paths, lengths and SHA-256 values are in `VOL_IV_B_COMBINATORIAL_papers_FLAGS_NOTE_READING_MANIFEST.json`. The source text is not copied into this deliverable.

`VOL_IV_B_COMBINATORIAL_papers_FLAGS_NOTE_INVENTORY.tsv` contains **80 individually written result/scope records**, with the requested nine fields. The existing current manuscript's 26 formal statement blocks and the relevant credit/definition passages were compared with these results. This is a new note-reading and placement review, not another full proof review of the manuscript. Earlier numerical enumerations in the K76 notes remain earlier evidence unless explicitly repeated in a separate event.

The filtered-manifold and cascade claims map to current FLAGS Theorems A–E and their exact lemmas. In particular, generator freedom is not promoted to an essential-image theorem; normalized-ball sphere conditions, orbit orthogonality and manifold links remain separate. The unrestricted map claims retain the fold and polygon counterexamples and the corrected internal-orbit bijectivity condition. The earlier overlapping-type gluing lemma is explicitly credited in the current manuscript to Hua (2026), Theorem 57.2, pp. 286–288, rather than presented as new.

The cube-symmetry, signed-cycle, torsor and small finite-group material is classical companion background. The note-only source corrections below are elementary and useful for the record, but they are **not missing specialist-level claims of the present FLAGS categories**: that paper studies finite admissibly filtered spaces/manifolds, their normalized incidence flags and its precisely restricted morphisms. A functor from finite surjections to partial-section posets and a quotient-face convention for a Euclidean cube are different objects. No paper source or PDF was changed.

Broader coning adjunctions, arbitrary paracartes, products and fibrations remain separately formulated source programmes. The inventory does not infer a modern unresolved-problem status from the manuscript's question marks. In particular the skew-cube question at scan 63 already has a prior dossier resolution, described in §4 below.

## 2. Partial-section reconstruction: the target category matters

The supplied transcription `source/his_text/76/76_scan050.tex:16–22` says that a surjection is sent to the inclusion poset of its partially defined sections, and describes a fully faithful functor from the **groupoid** of surjections into the category of ordered sets. The corresponding note is `K76-03_mathnotes.md:33,53,98–100`. The following argument checks the literal category issue after reading that candidate; it is not a blind reconstruction.

Let \(p:B\twoheadrightarrow I\) be a finite surjection. Identify a partial section with a subset \(S\subseteq B\) on which \(p\) is injective, including the empty subset. Write \(P(p)\) for this poset under inclusion.

**Counterexample to fullness into all monotone maps.** Take \(B=I=\{b\}\) and \(p\) the identity. Its groupoid of automorphisms has one element. But \(P(p)=\{\varnothing,\{b\}\}\) is a two-element chain. It has exactly three monotone self-maps: the identity and the two constant maps. The constants are not induced by any isomorphism of surjections. Thus the literal functor into the category with all monotone maps is not full.

**Corrected isomorphism statement.** The same construction is fully faithful when the target morphisms are poset isomorphisms between these partial-section posets. Here is a complete proof.

1. The empty section is the unique least element of \(P(p)\). The atoms immediately above it are precisely the singleton subsets of \(B\). Therefore the poset intrinsically recovers the set \(B\).
2. For two distinct atoms \(b,b'\), the pair has a common upper bound in \(P(p)\) precisely when \(p(b)\ne p(b')\). In one direction any upper section contains both and is injective under \(p\). In the other direction \(\{b,b'\}\) is itself a section. Thus equality of fibres is intrinsically recovered from nonexistence of a common upper bound, together with the diagonal relation.
3. Since \(p\) is surjective, its target \(I\) is recovered as the set of those equivalence classes. A poset isomorphism \(u:P(p)\to P(p')\) therefore induces bijections \(\alpha:B\to B'\) and \(\beta:I\to I'\) with \(p'\alpha=\beta p\).
4. Every partial section \(S\) is determined by the atoms below it, namely its elements. Consequently \(u(S)=\alpha(S)\). There is no remaining freedom in \(u\), and the isomorphism of surjections inducing it is unique.
5. Conversely, every pair of bijections \((\alpha,\beta)\) satisfying that square sends partial sections to partial sections and induces an order isomorphism. The two constructions are inverse.

This proof uses common upper bounds directly, so it does not depend on choosing maximal extensions or on an unspoken convention for the product of fibres. It resolves the elementary finite-set reconstruction issue without altering the current FLAGS morphism theorems. Those theorems already distinguish actual continuous maps, isotopy classes and the restricted equivariant maps appropriate to their different category.

## 3. Closed cube faces, open pieces and antipodal representatives

The first proposition on `76_scan050.tex:5–11` adds strict inequalities to coordinates not fixed by a partial section. With that insertion, the displayed set is the **relative interior** of the corresponding closed face. For one coordinate, the empty partial section gives \((-1,1)\), while fixing the positive endpoint gives \(\{1\}\). The endpoint is not a subset of the open interval. The familiar reverse-incidence relation therefore uses the closures of those pieces. This is the exact convention issue in `K76-03_mathnotes.md:94–96`; the choice between uncertain handwritten words is not settled by this mathematical observation.

Now take \(C=[-1,1]^n\), its central involution \(x\mapsto -x\), and the quotient map \(p:\partial C\to\partial C/\{\pm1\}\). Let \(F,F'\) be nonempty proper closed cube faces. The correct incidence condition is

\[
p(F)\subseteq p(F')
\quad\Longleftrightarrow\quad
F\subseteq F'\ \text{or}\ F\subseteq -F'.
\]

The forward implication follows because \(p^{-1}(p(F'))=F'\cup(-F')\). A proper closed cube face fixes at least one coordinate to \(+1\) or \(-1\), so \(F'\cap(-F')=\varnothing\). The sets \(F'\) and \(-F'\) are closed and disjoint, and the face \(F\) is connected. A connected subset of their disjoint union lies entirely in one of them: their intersections with \(F\) would otherwise give a separation. This proves the forward implication. Either containment on the right immediately implies the projected containment, proving the converse.

For the explicit failure with fixed representatives, take the lower-left vertex \((-1,-1)\) of a square and let \(F'\) be its top edge \(y=1\). The projected vertex belongs to the projected top edge because its antipode \((1,1)\) lies there, although the original lower-left vertex is not on that edge. This is the correction required by `76_scan063.tex:2–4` and the earlier note `K76-04_mathnotes.md:57,73`. No unqualified fixed-representative inclusion is retained.

The quotient can have intersections of closed cells that are unions of two cells. That observation does not contradict regular CW structure; it prevents calling every such intersection a single face. The current FLAGS chamber lemma already distinguishes regular simplicial cell structure from an ordinary simplicial complex obtained by barycentric subdivision. Hence this correction supplies source apparatus rather than a missing new manifold-recognition theorem.

## 4. The skew-cube question is already resolved in the earlier dossier

The question at `76_scan063.tex:17–24` assumes \(n\ge3\) and asks whether the composition

\[
\operatorname{Aut}(C)/\langle\sigma\rangle
\longrightarrow\operatorname{Aut}_{\mathrm{proj}}(\widetilde C)
\longrightarrow\operatorname{Aut}_{\mathrm{ord}}(\Phi(\widetilde C))
\]

is surjective. Here \(\widetilde C\) is the antipodal quotient of the cube boundary with its quotient cell structure. The manuscript suggests the oriented covering for odd \(n\) and explicitly leaves even \(n\) to examine.

The canonical prior question `Q:dossier-combinatorial-1-mp-d17-25` is already linked to `E:DOSSIER_COMBINATORIAL_1:D17-683`. Its full result record was reopened at `source/RESULTS_LEDGER_20261201/results/OTHER_other_sources_notes_papers_outside_results.tex:132901–132953`; its question link is at `QUESTIONS.tex:8142–8150`. The earlier argument uses the universal spherical cover for **both** parities, obtaining the group \(B_n/\{\pm I\}\). The orientation-cover shortcut applies only when \(n\) is odd.

That prior resolution is retained as a **duplicate earlier companion result**, not as a current open theorem or a new result in these eight papers. The earlier record identifies McMullen and Schulte's *Abstract Regular Polytopes*, §6C, as its projective-polytope literature lead, but expressly says that only publisher contents/summary were opened. This continuation does not convert that limited access into a book-proof verification. It also does not repeat or relabel the earlier universal-cover proof as a fresh independent re-proof.

## 5. Reproducible record export

`VOL_IV_B_COMBINATORIAL_papers_FLAGS_NOTE_EXPORT.py` requires only the delivered own `VOL_IV_B_COMBINATORIAL_papers_FLAGS_NOTE_ROWS.json`. It validates eighty distinct IDs, four source packets and the exact nine-column TSV round trip. Its isolated replay, using only those two files, is recorded separately. The exporter cannot read the original notes and does not claim to verify their mathematical contents.

This note-only inventory and the two explicit elementary corrections were read and prepared by GPT-6 Astra (OpenAI), ChatGPT Pro mode, on 3 December 2026; no human has checked them, and all earlier checks retain their earlier provenance.
