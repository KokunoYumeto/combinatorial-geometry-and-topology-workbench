# Separate root check of the external-cap numerical reconstruction

Reviewer: GPT-6 Astra Pro (OpenAI), ChatGPT Work, exact effort selector not exposed. The source-aware author is /root/paper88_sources_history; this root did not write the proposed proofs. This record was completed before either literal replacement was inserted.

## Exact reading and decision

The root read the complete frozen EXTERNAL_CAP_NUMERICAL_DATA_ANALYSIS.md, the complete proposal Markdown and JSON, and the actual public Toric v1 definitions and Theorem A (46–111), unique-difference-slice proof and its equivariance proof (194–243), Corollary2.3 and its proof (246–254), and full-cap equivalence with its morphism proof (450–459). The public source, proposal and closed paper5 base hashes were verified. The current paper88 candidate still has its original external-cap paragraph. The independent proof workers' records were not used for this check.

The two proposed replacements are accepted literally. The original unqualified assertion denies recovery that the cited theorem supplies. This is a new mathematics finding in paper88 and a newly discovered mathematics finding in the already-closed paper5. The latter was missed by the earlier audit, whose closure time, claim of zero mathematical findings, source, PDF and relevant records are preserved under paper5/records/prior_external_cap_correction. This supplementary correction supersedes that zero-finding conclusion; it does not pretend the finding was made at the earlier closure.

## Object maps and inverse identities

For the fixed marked normalization, s_h=(ell_h/(2pi))^2, F_h(s)=log r_h(s), P adds the two flag entries of an edge and keeps an external entry, and D takes signed differences s_{e,+}-s_{e,-}. The actual proved Toric map is (s,c) -> (PF(s),c,Ds), with inverse squared-length component s(y,d). The root checked that s denotes squared lengths, not their logarithms.

The numerical forgetful functor U sends a canonical equal-length cap system to its marked normalization, tensors q_e=c_e r_h r_hprime, and external radii r_l. Recover y_e=log|q_e|, y_l=log r_l and c_e=q_e/|q_e|. Equality of paired positive lengths gives Ds=0. Thus R recovers s(y,0), every canonical cap D_h(s(y,0)), and the boundary pairing w_h w_hprime=c_e. The theorem supplies every admissible y and every phase. Its injectivity proves R U is identity on the fixed framed cap presentation; its surjectivity and defining equations prove U R is identity on the numerical presentation. The recovered length is precisely 2pi sqrt(s_h), including the exact normalization constant. Loops use their two distinct flags, empty edge sets impose no differences, and components with no active flags have no length or cap coordinates.

## Morphisms and explicit frame transport

For a frame change e_h'=a_h e_h, a_h nonzero complex, the new radius is r_h'=r_h/|a_h| and the normalized disk coordinate is w_h'=(|a_h|/a_h)w_h. Hence q_e'=q_e/(a_h a_hprime) and c_e'=c_e |a_h a_hprime|/(a_h a_hprime). In real logarithms F'=F-log|a|, y'=y-Plog|a|; the squared lengths and d remain unchanged. The actual theorem's equivariance is therefore exactly the one required for recovery, not an informal identification of numbers with domains.

More generally, a label-preserving conformal normalization map f with f_*e_h=A_h e_h^target sends radii to |A_h|r_h and tensors to A_h A_hprime q_e. Transport the source canonical core and full caps by f. They have the same recovered squared lengths and numerical target, so the two uniqueness assertions (the inverse s and the canonical core) identify them with the target caps. The normalized disk coordinates obey w_h^target composed with f=(A_h/|A_h|) w_h; consequently pairings are also transported. U and R keep f itself. They are inverse on every Hom set and respect identity maps and compositions. This proves precisely the groupoid equivalence claimed in the replacement, with canonical identifications when frames/markings vary.

## Prescribed domains and the adverse control

A prescribed external domain D_l^* is imposed by the equation D_l(s(y,0))=D_l^*. Over the full toric product the analogous equation is D_l(s(y,d))=D_l^*. This is what Corollary2.3 states, and it does not negate recovery at d=0 from the complete numerical data.

The weaker projection retaining only one external radius has an explicit failed inverse. Take a fixed stable component with at least two active flags. The radius theorem's open image permits keeping one log radius fixed while varying another. Its inverse gives distinct length vectors. The one-cap rigidity result proves the external domains differ, even though the retained external radius agrees. This proves the exact relation between the two data maps; no categorical separation is asserted without a map or a counterexample.

The subsequent isotopy assertion is unchanged: the actual Toric Theorem C supplies two isotopic compatible cuts and the identity identification of their labelled three-point normalizations under which their tensors differ. The new reconstruction does not identify those unequal tensors. No later proof uses the false numerical-insufficiency sentence. In paper88 the remaining text is closing provenance/bibliography; in paper5 the subsequent cut-class moduli and analytic-cut boundary arguments use the actual tensor/cut constructions, not that assertion.

## Scope and implementation

The proof is source-aware and targeted; it is not a new whole-paper independent reproof. The already-checked Toric Theorem A is used at its exact public v1 locator, whose relevant blocks equal the closed corrected v3. Paper5's replacement concerns its two presentations of equal-length cap data and does not silently enlarge Proposition5.2's no-external-boundary statement. Both old and new literals are retained in the authored proposal and in the per-paper CHANGES records. The version3 closing sentence in paper5 is also updated to name this mathematical correction, as required; that factual provenance change introduces no mathematical premise.

Completed UTC: 2026-12-07T09:09:05.038679+00:00
