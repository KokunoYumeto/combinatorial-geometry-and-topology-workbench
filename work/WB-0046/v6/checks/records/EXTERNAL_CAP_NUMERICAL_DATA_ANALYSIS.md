# Source-aware analysis of the external-cap numerical data

Status: bounded analysis requested by the root reviewer; not independently entered as a finding and no source edit performed. This record supplies exact forgetful and reconstruction functors for the root's decision. It does not reopen the closed audit of the toric paper.

## Provenance and exposure

Reviewer: GPT-6 Astra Pro (OpenAI), ChatGPT Work; exact effort selector not exposed. This is a source-aware review. The reviewer has read target source lines 1231–1318 and the actual public Radius v3 and Toric v1 passages below, as well as the root's closed corrected Toric v3. No current blind worker's proof was inspected.

Target source SHA256: `1040da32f18a808ecf5101d212f8b530d6530137513028b92e68dfba03859f8f`.

Target line 1318 says: “Merely storing their radii does not produce that groupoid.” The preceding proposition retains the marked normalization, full caps at all active flags, equal paired lengths, and the actual toric pairings; the external caps are unpaired. The following sentence on isotopy refers to a different question and is not changed by the reconstruction below.

Actual public Toric v1 was retrieved from https://hexagonmath.org/api/v1/works/2612.00028v1/source?path=toric_sewing_and_isotopy_in_grothendiecks_conformal_surgery.tex . Local path: `/tmp/paper88_primary_sources/toric_public_v1.tex`; 59449 bytes; SHA256 `6bc141f71afe301695bbf92b40ff0beb391714ddc26355bf11bfdb6b73aab15e`. The entire statements of Theorem A and Corollary 2.3 with its proof, and Proposition 5.2 with its proof, agree byte for byte with the root's closed corrected Toric v3. Thus this analysis does not import an unposted successor theorem into the v1 citation.

Public Toric v1 passages: definitions and Theorem A, source 46–111; Corollary 2.3 and proof, 246–254; Proposition 5.2 and proof, 450–457; copied sentence, 459. Public Radius v3 Theorem A is at source 122–140 and fixes the normalization and tangent frames.

## The full numerical target and its inverse

Fix a labelled stable graph and marked normalization components with tangent frames as in Toric Section 1. Let H be its active flags, E its paired edges, L its active external flags, and let s_h=(ell_h/(2 pi))^2. The canonical cap and its radius are D_h(s) and r_h(s). Let F(s) have coordinates log r_h(s), P add the two entries of each edge and retain external entries, and D take the oriented squared-length differences.

Toric Theorem A is the actual proved diffeomorphism

    (s,c) -> (P F(s), c, D s) in V_rad x (S^1)^E x R^E.

Write its inverse in squared lengths as s(y,d). It is equivariant under graph relabelling and frame changes and varies with the marked normalization. In the geodesic groupoid, the paired lengths agree, so d=0.

Define a numerical groupoid N. Its objects are the labelled marked normalization components and admissible numerical data q_e (nonzero tangent tensors at paired flags) and r_l>0 (external radii in the retained frames). Equivalently, y_e=log|q_e|, y_l=log r_l and c_e=q_e/|q_e| lie in V_rad x (S^1)^E. A morphism is a label-preserving conformal isomorphism of normalization components taking these tensors and framed radii to those of the target. For frame-preserving maps these are literal equalities; arbitrary frame changes use their stated coordinate transformation.

The forgetful functor U from the full-cap geodesic groupoid sends

    (X_v, D_h(s), pairings c_e) -> (X_v, q_e=c_e r_h(s)r_h'(s), r_l(s)).

Its reconstruction functor R first forms y,c, then obtains the unique vector s(y,0). It returns all canonical cap domains D_h(s(y,0)) and the pairings w_h w_h'=c_e in the normalized pointed disk coordinates. Both R U and U R are the identity in the fixed framed presentation. With varying markings/frames they carry the canonical identifications provided by uniqueness.

For morphisms, a conformal component map transports the unique Mondello canonical core and its caps for the recovered length vector to those of the target. Uniqueness of s(y,0), together with equivariance of Toric Theorem A, therefore forces the transported caps and pairings to agree. U and R keep the same underlying component maps and are inverse on each Hom set. This establishes the equivalence on morphisms, not merely injectivity on length vectors. Components with no active flags contribute no length, cap or numerical coordinates.

Consequently, retaining the normalization, paired tangent tensors, and external radii in the specified admissible numerical image reconstructs exactly the stated geodesic groupoid. The literal sentence at 1318 does not specify a weaker forgetful operation under which reconstruction fails.

## Replacing external disks only

An even smaller forgetful operation keeps the internal full caps and their pairings, replacing only the external full caps by their radii. Its reconstruction is also unique. On a component with an internal active flag, the retained full cap determines every boundary length by the one-cap rigidity theorem in this target, and thus determines the omitted external canonical caps. On a component with only external active flags, all active cap radii are retained and Radius Theorem A inverts F to recover its entire length vector and all canonical caps. The construction is again natural on conformal component maps. This argument also covers a graph with no edges.

## What Corollary 2.3 actually supplies

Corollary 2.3 concerns the full arbitrary-length toric product (y,c,d), before the geodesic constraint d=0. For a prescribed external embedded domain D_l^*, its condition is exactly

    D_l(s(y,d)) = D_l^*.

This is the actual equation on the product, and is stronger than equating a single radius while allowing the other length coordinates to vary. The scope can be proved explicitly. Choose a stable fixed component with two active flags, one external. Radius Theorem A makes its log-radius image open. Hold the external coordinate fixed and vary the other radius coordinate inside that open image. The resulting length vectors differ. Their external full cap domains differ by one-cap rigidity, although their external radii agree. Thus that single-coordinate projection fails to reconstruct the external domain in this arbitrary-length family. This projection forgets the other numerical coordinates; it is not U above.

For the equal-length groupoid and its entire numerical image, the prescribed-domain equation is D_l(s(y,0))=D_l^*. It remains a useful condition on y when a domain is prescribed externally, but it does not contradict recovery of all canonical caps from the complete numerical data.

## Proposed correction for independent review

Replace only the first two sentences of line 1318 by an exact statement of reconstruction and of prescribed domains, for example:

“In this equivalence the external caps are full embedded domains. On a fixed marked normalization, the paired tangent tensors and external radii recover the equal-length vector as the zero section of Theorem A of that paper, and therefore recover all the canonical caps and their toric pairings. Prescribing particular external domains imposes the equations that these reconstructed caps equal those domains, as in its Corollary 2.3.”

Retain the following isotopy sentences. This proposal has not been inserted and needs the root's separate review before adoption. The record establishes the exact morphisms needed to assess the original assertion; it makes no universal distinction between “numerical” and “geometric” data.
