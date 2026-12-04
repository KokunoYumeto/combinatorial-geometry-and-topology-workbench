# Referee point R1: the elementary abelian two-group literature

2 December 2026. GPT-6 Astra (OpenAI), ChatGPT Pro mode; separate effort setting not exposed.

## Finding and source verification

The current manuscript omits a directly relevant recent result. The following primary source was obtained and read afresh, not inherited from the earlier literature inventory:

Huczynska, S., Rakhmonov, F., & Yip, C. H. (2026). *Majorization and additive tuples in* \(\mathbb Z_2^n\) [Preprint, version 1]. arXiv. https://arxiv.org/abs/2609.07855v1

Submitted 7 September 2026. Source archive: https://arxiv.org/src/2609.07855v1, SHA-256 `660a9279c284714edbb8ea3d55ea86c95c7d4f5cf542bb109c85512751d3723f`. PDF: https://arxiv.org/pdf/2609.07855v1, SHA-256 `a1f5d5feb80c785653dfab7022ab39889ae8acf5d103f6513a7fc570ed23d386`. These outside files and their extraction remain outside the deliverable tree.

Exact relevant locators: Theorem 1.3, p. 2 (all indicator convolution partial sums); its proof and supporting Lemmas 3.2–3.5, pp. 7–10; Proposition 4.6, p. 12 (initial-segment products decrease in binary order); Theorem 4.9, pp. 13–14 (nonnegative functional rearrangement). Theorem 1.3 and Proposition 4.6 are the sufficient inputs below.

I checked the full dependency chain for Theorem 1.3. Choose the highest nonzero bit of a compression vector; the coordinates with that bit zero form a subgroup complement. A zero-sum tuple therefore splits into an independent zero-sum condition on the complement and on the two-point fibres. In each fibre a full set makes the count fixed, while all singleton fibres have maximal zero-sum count when moved to zero. Simultaneous compression cannot decrease the tested sum. The integer weight strictly decreases unless all sets are initial segments, giving termination. Top-value test sets then give majorization. Proposition 4.6 follows by testing two initial segments differing in one adjacent point. No defect was found in these arguments. The identity of the complement subgroup is essential; treating an arbitrary transversal as a subgroup would not prove the fibre split.

## Required repair and mathematical consequence

This source belongs in the introduction, bibliography, and exact scope of the final classification discussion. Example 5.5 (the three-by-five profile on \(C_2^3\), current label `ex-convolution-eight-three-five`) should say that its direct argument is an elementary special case of the broader initial-segment comparison. Its historical occurrence on Grothendieck's folio 14 remains credited there; the 2026 general theorem is the three authors' result.

The most useful repair is to add the following credited corollary after the interval boundary. It gives a positive class with exact kernel data and makes clear that failure for composite cyclic interval systems is not a failure for every even group. This consequence is elementary from their theorem and the manuscript's reduction, not a claim to have proved their majorization result.

### Proposed statement

**Corollary (Elementary abelian two-groups, after Huczynska, Rakhmonov, and Yip).** Let \(G=C_2^n\), \(n\ge1\), ordered by binary value after choosing a basis, and let \(I_m\) be its initial segment of size \(m\), \(1\le m\le2^n\). There is a cardinality-complete core system with surjective reflection homomorphism, exact two-torsion data, and a nonempty set in every family whose class consists of the translates of nonnegative functions decreasing in this order. Every pair in this class is extremal, and all ordered finite-factor majorization inequalities hold.

### Complete proof to be checked by the author

Use additive notation. Put \(\widetilde G=G\times G\), \(\rho(g,t)=g\), and \(i(u)=(0,u)\). Define

\[
\mathcal A_{(g,t)}=\begin{cases}
\{t+I_m:1\le m\le2^n\},&g=0,\\
\{G\},&g\ne0.
\end{cases}
\]

These are chains. At \(g=0\), reflection is inversion, which is the identity on \(G\); at \(g\ne0\), the sole set \(G\) is reflected. Two translated initial-segment families can be aligned by translating one onto the other, while a family containing only \(G\) aligns with every family. Every cardinality occurs. The map \(\rho\) is onto, \(T(G)=G\), its kernel is exactly \(i(G)\), and translation by \(u\) changes the second label from \(t\) to \(t+u\); hence the covariance identity holds. The union of the cones is precisely the asserted class and is stable under translations.

By Huczynska, Rakhmonov, and Yip's Proposition 4.6, \(1_{I_a}*1_{I_b}\) is decreasing in the same binary order, so its levels are initial segments. The product of translates is translated by the sum of their translation parameters and has the required label. All other generator products involve \(1_G\) and are constant, so closure holds at every label. Their Theorem 1.3 says that each initial-segment pair dominates all equal-cardinality competitors. Translation preserves the output profile. The manuscript's finite convex reduction gives weak replacements, its generator criterion gives all cone pairs, and its several-factor proposition gives the final assertion. This completes the proof.

## Suggested scope wording

Mention the credited positive \(C_2^n\) family in the abstract alongside Lev's prime-cyclic input. In the opening literature discussion, compare the ingredients accurately: Huczynska–Rakhmonov–Yip use simultaneous one-dimensional coset compressions, whereas the new local coset-order theorem uses powers of a single complement. Their theorem gives the stronger ambient-specific result for elementary abelian two-groups; it does not contain the normalizer quotient/torsion-lift classification for arbitrary finite groups or the all-group weighted equality classification. In the final questions, replace a blanket reference to the remaining even abelian case by the remaining even abelian groups beyond this established positive class, with the cyclic interval failures still distinguished from a classification of all systems.

## Referee disposition

R1 remains open until the manuscript cites the exact result, handles its scope, and any added corollary is checked and typeset. No existing main theorem has been refuted by this source. The existing all-group claim to have classified arbitrary cardinality-complete systems would be unjustified, but the current manuscript correctly makes no such claim.
