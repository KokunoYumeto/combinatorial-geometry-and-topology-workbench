# Changes for hexagon:2612.00028, prepared version 3

This version corrects the claim about numerical external-cap data: on the equal-length toric source, the marked normalization, paired tangent tensors and external conformal radii reconstruct every full cap and pairing, with inverse maps on objects and morphisms. It also adds the four verified Radnell–Schippers, Yamada/Hu–Norton and Erbin literature credits and corrects the radius-paper title/version. The reconstruction correction was discovered during the later audit of2612.00005, after the earlier audit had missed it; the original closure history is retained. The corrected source, complete19-change diff, final three-pass build and all18page checks are accepted.

## C01 — Title date

Kind: presentation.

Old:

```tex
\date{6 December 2026}
```

New:

```tex
\date{7 December 2026}
```

Reason: Identify the actual date of the prepared next version.

Check: Current client date; source date literal checked before insertion.

## C02 — Credit, known inputs, and scope: after classical plumbing paragraph

Kind: credit and citation.

Old:

```tex
The quasisymmetric welding theorem and rectifiable-boundary regularity used later are established results.
```

New:

```tex
Convergent variational expansions for fixed-coordinate plumbing were obtained by Yamada \cite[Theorems~3--4, pp.~123--127; Example~1, pp.~140--142]{Yamada}. The cubic calculation here extracts the normalized four-point coefficient needed for the canonical-cap comparison.

The quasisymmetric welding theorem and rectifiable-boundary regularity used later are established results.
```

Reason: Credit the earlier convergent fixed-coordinate expansion machinery and its genus-zero coordinate example.

Check: Separate pre-insertion primary-source and exact-map check in NONAUTHOR_LITERATURE_CREDIT_CHECK.md; root read the complete report and sources/comparison, then accepted.

## C03 — Credit, known inputs, and scope: after Yamada credit

Kind: credit and citation.

Old:

```tex
The quasisymmetric welding theorem and rectifiable-boundary regularity used later are established results.
```

New:

```tex
Erbin also gives the exact M\"obius-coordinate sewing $Z(q)=(q+4b^2)^2/(16b^2q)$, where $b$ denotes his stub parameter \cite[paragraph ``The asymmetric cubic vertex'']{Erbin}; writing $\xi$ for his component coordinate and setting $z=1-\xi$, parameter $t=q/b^2$, and the corresponding ordering of the four marks, it is the specialization $\beta_1=\beta_2=1/4$ of Theorem~\ref{thm-toric-cubic}, for which $\Lambda=1/Z=t/(1+t/4)^2$.

The quasisymmetric welding theorem and rectifiable-boundary regularity used later are established results.
```

Reason: Credit the verified all-orders Mobius special case under the explicit component, parameter and marking maps.

Check: Separate pre-insertion NONAUTHOR_ERBIN_SPECIAL_CASE_CHECK.md; root read the complete report and actual primary paragraph, verified all four marked-point maps and parameter rescaling.

## C04 — Immediately before Proposition 5.2

Kind: credit and citation.

Old:

```tex
\begin{proposition}[The full-cap geodesic equivalence]\label{prop-toric-full-cap-equivalence}
```

New:

```tex
The passage between full cap coordinates and parametrized boundaries is the border--puncture correspondence of Radnell and Schippers \cite[Theorem~5.9]{RadnellSchippers}; their Theorem~6.7 proves holomorphicity of sewing. The next proposition records its restriction to canonical caps with equal-length pairings, including the compatibility of the sewn hyperbolic metric.

\begin{proposition}[The full-cap geodesic equivalence]\label{prop-toric-full-cap-equivalence}
```

Reason: Credit the established cap/border passage and holomorphic sewing, with the exact canonical equal-length restriction.

Check: Separate pre-insertion primary-source and exact-map check in NONAUTHOR_LITERATURE_CREDIT_CHECK.md; root read the complete report and sources/comparison, then accepted.

## C05 — Bibliography: RadiusDomain

Kind: credit and citation.

Old:

```tex
\bibitem{RadiusDomain}
The radius domain and geodesic-gluing image in {Grothendieck}'s conformal
  surgery.
\newblock Shapes and stratifications, II: combinatorial geometry and topology,
  conformal surgery, and his teaching, 2026.
\newblock AI-produced paper, hexagon:2612.00008, Theorems A--C, Lemmas 3.1 and 4.3,
  Section 6 and Example 7.1.
\newblock \url{https://hexagonmath.org/2612.00008}.
```

New:

```tex
\bibitem{RadiusDomain}
Canonical caps are determined by their conformal radii, which fill the strict
  support domain.
\newblock Shapes and stratifications, II: combinatorial geometry and topology,
  conformal surgery, and his teaching, 2026.
\newblock AI-produced paper, hexagon:2612.00008v2, Theorems A--C,
  Lemmas 3.1 and 4.3, Section 6 and Example 7.1.
\newblock \url{https://hexagonmath.org/2612.00008v2}.
```

Reason: Use the actual v2 title and explicit versioned locator; all cited mathematical locators remain correct.

Check: SOURCE_AUDIT.md S01 and its exact original/corrected radius-source crosswalk; root checked the actual cited title and locators and accepted the complete source report.

## C06 — Bibliography: new Erbin entry

Kind: credit and citation.

Old:

```tex
\bibitem{FarbMargalit}
```

New:

```tex
\bibitem{Erbin}
Harold Erbin.
\newblock A cubic closed string field theory, 2026.
\newblock arXiv:2611.14670v1, paragraph ``The asymmetric cubic vertex''.
\newblock \url{https://arxiv.org/abs/2611.14670v1}.

\bibitem{FarbMargalit}
```

Reason: Supply the exact version and named paragraph of the credited rational sewing calculation.

Check: Separate pre-insertion NONAUTHOR_ERBIN_SPECIAL_CASE_CHECK.md; root read the complete report and actual primary paragraph, verified all four marked-point maps and parameter rescaling.

## C07 — Bibliography: new RadnellSchippers entry

Kind: credit and citation.

Old:

```tex
\bibitem{RadiusDomain}
```

New:

```tex
\bibitem{RadnellSchippers}
David Radnell and Eric Schippers.
\newblock Quasisymmetric sewing in rigged {Teichm\"uller} space.
\newblock {\em Communications in Contemporary Mathematics}, 8:481--534, 2006.
\newblock arXiv:math-ph/0507031v2, Theorems 5.9 and 6.7.
\newblock \url{https://arxiv.org/abs/math-ph/0507031v2}.

\bibitem{RadiusDomain}
```

Reason: Supply the verified article and exact theorem numbering in the stated v2 source.

Check: Separate pre-insertion primary-source and exact-map check in NONAUTHOR_LITERATURE_CREDIT_CHECK.md; root read the complete report and sources/comparison, then accepted.

## C08 — Bibliography: new Yamada entry

Kind: credit and citation.

Old:

```tex
\bibitem{Younsi}
```

New:

```tex
\bibitem{Yamada}
Akira Yamada.
\newblock Precise variational formulas for abelian differentials.
\newblock {\em Kodai Mathematical Journal}, 3:114--143, 1980.
\newblock Theorems 3--4, pp.~123--127; Example 1, pp.~140--142.
\newblock \url{https://doi.org/10.2996/kmj/1138036124}.

\bibitem{Younsi}
```

Reason: Supply the actual journal and exact verified expansion/example locators.

Check: Separate pre-insertion primary-source and exact-map check in NONAUTHOR_LITERATURE_CREDIT_CHECK.md; root read the complete report and sources/comparison, then accepted.

## C09 — Closing provenance paragraph

Kind: presentation.

Old:

```tex

\begingroup
\raggedright
\begin{thebibliography}{10}
```

New:

```tex

Version~3 (7 December 2026): GPT-6 Astra Pro (OpenAI, ChatGPT Work) checked this paper, added the Radnell--Schippers, Yamada and Erbin credits, and corrected the title and version of the radius-paper citation.

\begingroup
\raggedright
\begin{thebibliography}{10}
```

Reason: Name this check and the exact correction scope in the required single closing sentence.

Check: Current model/mode/date and accepted correction list checked literally; original historical paragraphs, disclosure, CC0 and record links are retained.

## C10 — records/SOURCES.tsv: RadiusDomain

Kind: credit and citation.

Old:

```json
{
  "key": "RadiusDomain",
  "citation": "The radius domain and geodesic-gluing image in {Grothendieck}'s conformal surgery. Shapes and stratifications, II: combinatorial geometry and topology, conformal surgery, and his teaching, 2026. AI-produced paper, hexagon:2612.00008, Theorems A--C, Lemmas 3.1 and 4.3, Section 6 and Example 7.1. https://hexagonmath.org/2612.00008.",
  "address": "https://hexagonmath.org/2612.00008",
  "used": "cited in the paper",
  "how_read": "see PROVENANCE.md, Citations"
}
```

New:

```json
{
  "key": "RadiusDomain",
  "citation": "Canonical caps are determined by their conformal radii, which fill the strict support domain. Shapes and stratifications, II: combinatorial geometry and topology, conformal surgery, and his teaching, 2026. AI-produced paper, hexagon:2612.00008v2, Theorems A--C, Lemmas 3.1 and 4.3, Section 6 and Example 7.1. https://hexagonmath.org/2612.00008v2.",
  "address": "https://hexagonmath.org/2612.00008v2",
  "used": "cited in the paper",
  "how_read": "see PROVENANCE.md, Citations"
}
```

Reason: S01: actual v2 title, identifier and URL; unchanged mathematical locators and original historical how_read field.

Check: Separate final source/history check; exact source identities and current primary reports; root read the old/new dictionaries and final metadata table. METADATA_CHANGES.json and SOURCES.diff bind the complete change, with seventeen original rows preserved byte for byte.

## C11 — records/SOURCES.tsv: Erbin

Kind: credit and citation.

Old:

```json
null
```

New:

```json
{
  "key": "Erbin",
  "citation": "Harold Erbin. A cubic closed string field theory, 2026. arXiv:2611.14670v1, paragraph ``The asymmetric cubic vertex''. https://arxiv.org/abs/2611.14670v1.",
  "address": "https://arxiv.org/abs/2611.14670v1",
  "used": "cited in the paper",
  "how_read": "Current primary TeX check: NOVELTY_SCOPE.md; separate source and marking-map check: NONAUTHOR_ERBIN_SPECIAL_CASE_CHECK.md; final literal check: FINAL_SOURCE_AND_HISTORY_CHECK.md"
}
```

Reason: Metadata entry for newly adopted manuscript credit.

Check: Separate final source/history check; exact source identities and current primary reports; root read the old/new dictionaries and final metadata table. METADATA_CHANGES.json and SOURCES.diff bind the complete change, with seventeen original rows preserved byte for byte.

## C12 — records/SOURCES.tsv: RadnellSchippers

Kind: credit and citation.

Old:

```json
null
```

New:

```json
{
  "key": "RadnellSchippers",
  "citation": "David Radnell and Eric Schippers. Quasisymmetric sewing in rigged {Teichm\\\"uller} space. {\\em Communications in Contemporary Mathematics}, 8:481--534, 2006. arXiv:math-ph/0507031v2, Theorems 5.9 and 6.7. https://arxiv.org/abs/math-ph/0507031v2.",
  "address": "https://arxiv.org/abs/math-ph/0507031v2",
  "used": "cited in the paper",
  "how_read": "Current primary reading by /root and /root/paper5_blind_fibers: ROOT_LITERATURE_COMPARISON_PROPOSAL.md and NONAUTHOR_LITERATURE_CREDIT_CHECK.md; final literal check: FINAL_SOURCE_AND_HISTORY_CHECK.md"
}
```

Reason: Metadata entry for newly adopted manuscript credit.

Check: Separate final source/history check; exact source identities and current primary reports; root read the old/new dictionaries and final metadata table. METADATA_CHANGES.json and SOURCES.diff bind the complete change, with seventeen original rows preserved byte for byte.

## C13 — records/SOURCES.tsv: Yamada

Kind: credit and citation.

Old:

```json
null
```

New:

```json
{
  "key": "Yamada",
  "citation": "Akira Yamada. Precise variational formulas for abelian differentials. {\\em Kodai Mathematical Journal}, 3:114--143, 1980. Theorems 3--4, pp. 123--127; Example 1, pp. 140--142. https://doi.org/10.2996/kmj/1138036124.",
  "address": "https://doi.org/10.2996/kmj/1138036124",
  "used": "cited in the paper",
  "how_read": "Current primary reading by /root and /root/paper5_blind_fibers: ROOT_LITERATURE_COMPARISON_PROPOSAL.md and NONAUTHOR_LITERATURE_CREDIT_CHECK.md; final literal check: FINAL_SOURCE_AND_HISTORY_CHECK.md"
}
```

Reason: Metadata entry for newly adopted manuscript credit.

Check: Separate final source/history check; exact source identities and current primary reports; root read the old/new dictionaries and final metadata table. METADATA_CHANGES.json and SOURCES.diff bind the complete change, with seventeen original rows preserved byte for byte.

## C14 — Credit, known inputs, and scope: Yamada paragraph

Kind: credit and citation.

Old:

```tex
The cubic calculation here extracts the normalized four-point coefficient needed for the canonical-cap comparison.
```

New:

```tex
Hu and Norton give a convergent recursive construction of normalized Abelian differentials under simultaneous plumbing \cite[Theorem~3.3, equations~(3.3) and~(3.9); Remark~3.5; \S5.3]{HuNorton}. The cubic calculation here extracts the normalized four-point coefficient needed for the canonical-cap comparison.
```

Reason: Complete the prior optional variational-formula lead with the actual simultaneous-plumbing recursion and the proved auxiliary-period/cross-ratio map.

Check: HU_NORTON_LEAD_DISPOSITION.md and separate NONAUTHOR_HU_NORTON_CHECK.md completed and read in full by root before insertion; exact approved sentence retained.

## C15 — Bibliography: new HuNorton entry

Kind: credit and citation.

Old:

```tex
\bibitem{HubbardKoch}
```

New:

```tex
\bibitem{HuNorton}
Xuntao Hu and Chaya Norton.
\newblock General variational formulas for Abelian differentials, 2018.
\newblock arXiv:1706.05366v2, Theorem 3.3, equations (3.3) and (3.9),
  Remark 3.5 and \S5.3.
\newblock \url{https://arxiv.org/abs/1706.05366v2}.

\bibitem{HubbardKoch}
```

Reason: Supply the exact version, authors, title and inspected construction locators.

Check: Actual arXiv v2 primary source/PDF and version history; separate nonauthor report verifies 16 May 2018 version, exact normalization and locators.

## C16 — Closing provenance paragraph: literature list

Kind: presentation.

Old:

```tex
added the Radnell--Schippers, Yamada and Erbin credits
```

New:

```tex
added the Radnell--Schippers, Yamada, Hu--Norton and Erbin credits
```

Reason: Make the single closing check sentence include the final adopted credit.

Check: Literal comparison with the accepted amendment list; one closing sentence retained.

## C17 — records/SOURCES.tsv: HuNorton

Kind: credit and citation.

Old:

```json
null
```

New:

```json
{
  "key": "HuNorton",
  "citation": "Xuntao Hu and Chaya Norton. General variational formulas for Abelian differentials, 2018. arXiv:1706.05366v2, Theorem 3.3, equations (3.3) and (3.9), Remark 3.5 and \\S5.3. https://arxiv.org/abs/1706.05366v2.",
  "address": "https://arxiv.org/abs/1706.05366v2",
  "used": "cited in the paper",
  "how_read": "Current versioned primary reading: HU_NORTON_LEAD_DISPOSITION.md; separate primary and exact-map check: NONAUTHOR_HU_NORTON_CHECK.md; final literal and metadata check: FINAL_HU_NORTON_SOURCE_DELTA.md"
}
```

Reason: Complete the previously identified Hu–Norton optional methods-credit lead with the actual v2 recursion and exact target-family comparison; grouped with Yamada in existing finding C1.

Check: Root read the full separate source-delta report and exact row. Both complete primary comparison reports were accepted before insertion. The final metadata has22 keys and34 citation uses; all prior21 rows remain byte-identical.

## C18 — new mathematics M1: numerical reconstruction of full external caps

Location: paragraph immediately after the full-cap geodesic equivalence. Discovered during entry88 after the original paper5 closure.

Old text:

```tex
Full external disks can also be retained, but their equality as embedded domains is then part of the data; Corollary~\ref{cor-toric-dimensions-disks} states the extra condition in numerical coordinates. Merely storing their radii does not produce that groupoid. Likewise, choosing the geodesic representative first gives a well-defined operation on isotopy classes, but it is a different operation from canonical capping of an arbitrary compatible analytic representative. Theorem~\ref{thm-toric-isotopy} separates them.
```

New text:

```tex
Full external disks can also be retained. On the equal-length toric source they are reconstructed from the marked normalization, paired tangent tensors and external radii. In the chosen tangent frames, put
\[
 y_e=\log|q_e|,\qquad y_l=\log r_l,\qquad c_e=q_e/|q_e|.
\]
Write $s(y,d)$ for the squared-length part of the inverse in Theorem~\ref{thm-toric-fibers}. Equal paired lengths impose $d=0$, so numerical data in its admissible image recover $s(y,0)$ and hence every full canonical cap, with boundary length $2\pi\sqrt{s_h(y,0)}$, and every pairing $w_hw_{h'}=c_e$. A label-preserving conformal isomorphism of the marked normalizations respecting these numerical data transports the reconstructed caps and pairings to one another, by uniqueness of the inverse and of the canonical cores and by equivariance under frame changes. Keeping the underlying component maps makes forgetting and reconstruction inverse on morphisms as well as on objects of these two presentations of the equal-length cap data. For prescribed external domains $D_l^*$ the additional equations are $D_l(s(y,0))=D_l^*$; Corollary~\ref{cor-toric-dimensions-disks} states the corresponding equations on the full toric product before $d=0$ is imposed. Likewise, choosing the geodesic representative first gives a well-defined operation on isotopy classes, but it is a different operation from canonical capping of an arbitrary compatible analytic representative. Theorem~\ref{thm-toric-isotopy} separates them.
```

Reason: The unqualified denial of numerical reconstruction contradicts the exact inverse s(y,0) in the cited Toric Theorem A. The replacement proves the inverse on objects and morphisms and states the prescribed-domain equations.

Check: separate root full proof/literal check before insertion, ROOT_EXTERNAL_CAP_CORRECTION_PRECHECK.md; authored exact proposal EXTERNAL_CAP_RECONSTRUCTION_PROPOSAL.json under entry88 records.

## C19 — check provenance scope

Kind: presentation; factual audit attribution required by the prompt.

Old text:

```tex
Version~3 (7 December 2026): GPT-6 Astra Pro (OpenAI, ChatGPT Work) checked this paper, added the Radnell--Schippers, Yamada, Hu--Norton and Erbin credits, and corrected the title and version of the radius-paper citation.
```

New text:

```tex
Version~3 (7 December 2026): GPT-6 Astra Pro (OpenAI, ChatGPT Work) checked this paper, added the Radnell--Schippers, Yamada, Hu--Norton and Erbin credits, corrected the title and version of the radius-paper citation, and corrected the numerical reconstruction of full external caps by giving its inverse on objects and morphisms.
```

Reason and check: records the new M1 mathematical correction checked by the separate root before insertion; model/mode/date preserved.
